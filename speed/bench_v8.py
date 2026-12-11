"""12-12 JMB_HARD：sorryhyun/paddleocr-vl-1.6-manga-lora v8_preview（commit 3ac66a6b）在 RTX 4070 上测速 + 逐框读法。
沿用 Hard 榜单测速脚本（run_eval.py 逐张 bs1 延迟 + 读法；speed2.py 固定 512 张最大吞吐），只加本模型适配器。
加载照抄模型卡（根卡 Usage + v8_preview 卡 Loading）：底座 tie_word_embeddings=False、bf16 加载 → PEFT merge → lm.safetensors
（strict=False，断言无多余键）→ vocab.safetensors 两行（♡ 💢）写进 embed 与 lm_head（id 101316/101317，不扩表）；之后转 PVL_DTYPE。
提示 "OCR:"；greedy；max_new_tokens PVL_MAXNEW（默认 80，同卡）；use_cache=True；longest_edge 1280·28²；左填充。裁图原样（同榜单其他模型）。
输出 = decode(skip_special_tokens).strip()，保留换行（同 v6 预测文件；RIN 去空白）。
  BENCH_ROOT=/data/jmb_bench PVL_DTYPE=fp16 python bench_v8.py smoke|preds|speed2 MODEL_NAME"""
import atexit, json, os, sys, time
import numpy as np
import torch
MODE, NAME = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], NAME]
import run_eval as RE  # noqa: E402
import speed2 as S2  # noqa: E402
M = RE.MODELS
DT = {"fp16": torch.float16, "bf16": torch.bfloat16, "fp32": torch.float32}[os.environ.get("PVL_DTYPE", "fp16")]
MAXNEW = int(os.environ.get("PVL_MAXNEW", "80"))
BASE, V8 = M / "base", M / "v8"
_P = {}
STAT = {"hit_max": 0, "n_out": 0}
atexit.register(lambda: print("PVL_STAT", json.dumps({**STAT, "dtype": str(DT), "maxnew": MAXNEW}), flush=True))

def _tokens():
    from safetensors import safe_open
    with safe_open(str(V8 / "vocab.safetensors"), "pt") as f:
        return f.metadata()["tokens"].split("\t"), {k: f.get_tensor(k) for k in ("embed", "lm_head")}

def processor():
    if "proc" not in _P:
        from transformers import AutoProcessor
        from tokenizers import AddedToken
        proc = AutoProcessor.from_pretrained(BASE)
        toks, _ = _tokens()
        proc.tokenizer.add_tokens([AddedToken(t, normalized=False, special=False) for t in toks])
        ids = proc.tokenizer.convert_tokens_to_ids(toks)
        assert toks == ["♡", "💢"] and ids == [101316, 101317], (toks, ids)
        msgs = [{"role": "user", "content": [{"type": "image"}, {"type": "text", "text": "OCR:"}]}]
        _P.update(proc=proc, ids=ids, prompt=proc.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False),
                  size={"shortest_edge": proc.image_processor.size["shortest_edge"], "longest_edge": 1280 * 28 * 28})
    return _P["proc"]

def prep(imgs):
    proc = processor()
    x = proc(text=[_P["prompt"]] * len(imgs), images=[i.convert("RGB") for i in imgs], padding=True, padding_side="left",
             return_tensors="pt", images_kwargs={"size": _P["size"]})
    return {k: (v.numpy() if isinstance(v, torch.Tensor) else v) for k, v in dict(x).items()}

def build_infer():
    from peft import PeftModel
    from safetensors.torch import load_file
    from transformers import AutoModelForImageTextToText
    proc = processor()
    t0 = time.time()
    model = AutoModelForImageTextToText.from_pretrained(BASE, dtype=torch.bfloat16, attn_implementation="sdpa", tie_word_embeddings=False)
    model = PeftModel.from_pretrained(model, str(V8)).merge_and_unload()
    lm = load_file(str(V8 / "lm.safetensors"))
    miss = model.load_state_dict(lm, strict=False)
    assert not miss.unexpected_keys, miss.unexpected_keys[:5]
    emb, head = model.get_input_embeddings().weight, model.get_output_embeddings().weight
    assert emb.data_ptr() != head.data_ptr(), "embed and lm_head are tied"
    toks, rows = _tokens(); ids = torch.tensor(_P["ids"])
    assert emb.shape[0] == head.shape[0] == 103424, (emb.shape, head.shape)
    with torch.no_grad():
        for w, k in ((emb, "embed"), (head, "lm_head")): w[ids] = rows[k].to(w.dtype)
    model = model.to(DT).cuda().eval()
    pad = proc.tokenizer.pad_token_id
    print("PVL_LOAD", json.dumps({"s": round(time.time() - t0, 1), "cls": type(model).__name__, "lm_keys": len(lm), "missing_after_lm": len(miss.missing_keys),
                                  "attn": model.config._attn_implementation, "n_params": sum(p.numel() for p in model.parameters()), "dtype": str(DT),
                                  "tie": bool(getattr(model.config, "tie_word_embeddings", None))}), flush=True)

    @torch.inference_mode()
    def infer(x):
        x = {k: (torch.from_numpy(v) if isinstance(v, np.ndarray) else v) for k, v in x.items()}
        x = {k: (v.cuda().to(DT) if v.is_floating_point() else v.cuda()) if isinstance(v, torch.Tensor) else v for k, v in x.items()}
        g = model.generate(**x, max_new_tokens=MAXNEW, do_sample=False, use_cache=True, pad_token_id=pad)
        n = x["input_ids"].shape[-1]; out = []
        for r in g[:, n:]:
            STAT["n_out"] += 1; STAT["hit_max"] += int((r != pad).sum()) >= MAXNEW
            out.append(proc.tokenizer.decode(r, skip_special_tokens=True).strip())
        return out
    return infer

def _re():
    infer = build_infer()
    return lambda imgs: infer(prep(imgs))

RE.ADAPTERS[NAME] = _re
S2.ADAPTERS[NAME] = lambda: ((lambda: prep), build_infer)

if MODE == "smoke":
    gt, imgs = RE.load_images(); predict = RE.ADAPTERS[NAME](); sub = gt[:16]
    t = time.perf_counter(); preds = [predict([imgs[g["key"]]])[0] for g in sub]; RE.sync()
    for p, g in zip(preds, sub): print(repr(g["text_rin"]), "->", repr(p), flush=True)
    b = predict([imgs[g["key"]] for g in sub]); print("SMOKE_BATCH16_SAME", sum(x == y for x, y in zip(b, preds)), "/ 16", flush=True)
    print(f"SMOKE {NAME}: {1000 * (time.perf_counter() - t) / 16:.1f} ms/img, mem {torch.cuda.max_memory_allocated() / 2**20:.0f} MB", flush=True)
elif MODE == "preds":
    sys.argv = [sys.argv[0], NAME, "--stage", "preds"]; RE.main()
elif MODE == "speed2":
    sys.argv = [sys.argv[0], NAME, "--check", "64"]; S2.main()
else:
    raise SystemExit(MODE)
