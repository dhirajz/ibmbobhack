# 🤖 Supported watsonx.ai Models

## Current Configuration

The Adaptive Viva Examiner is configured to use:
**`ibm/granite-3-8b-instruct`**

This is IBM's latest Granite 3 model optimized for instruction-following tasks.

---

## Available Models (as of 2026)

### Recommended for This Project

#### 1. **ibm/granite-3-8b-instruct** ⭐ (Current)
- **Best for**: General instruction following, Q&A generation
- **Size**: 8B parameters
- **Speed**: Fast
- **Cost**: Low
- **Use case**: Perfect for viva questions and evaluation

#### 2. **meta-llama/llama-3-3-70b-instruct**
- **Best for**: Complex reasoning, detailed evaluation
- **Size**: 70B parameters
- **Speed**: Slower
- **Cost**: Higher
- **Use case**: More sophisticated answer evaluation

#### 3. **meta-llama/llama-3-1-8b**
- **Best for**: Balanced performance
- **Size**: 8B parameters
- **Speed**: Fast
- **Cost**: Low
- **Use case**: Alternative to Granite

---

## All Supported Models

### IBM Granite Models
- `ibm/granite-3-1-8b-base`
- `ibm/granite-3-8b-instruct` ⭐ (Recommended)
- `ibm/granite-4-h-small`
- `ibm/granite-8b-code-instruct`
- `ibm/granite-guardian-3-8b`

### Meta Llama Models
- `meta-llama/llama-3-1-70b-gptq`
- `meta-llama/llama-3-1-8b`
- `meta-llama/llama-3-2-11b-vision-instruct`
- `meta-llama/llama-3-2-90b-vision-instruct`
- `meta-llama/llama-3-3-70b-instruct`
- `meta-llama/llama-4-maverick-17b-128e-instruct-fp8`
- `meta-llama/llama-guard-3-11b-vision`

### Mistral Models
- `mistral-large-2512`
- `mistralai/mistral-medium-2505`
- `mistralai/mistral-small-3-1-24b-instruct-2503`

### Other Models
- `openai/gpt-oss-120b`

### Embedding Models (Not for text generation)
- `ibm/granite-embedding-278m-multilingual`
- `ibm/slate-125m-english-rtrvr-v2`
- `ibm/slate-30m-english-rtrvr-v2`
- `intfloat/multilingual-e5-large`
- `sentence-transformers/all-minilm-l6-v2`
- `cross-encoder/ms-marco-minilm-l-12-v2`

### Time Series Models (Not for text generation)
- `ibm/granite-ttm-512-96-r2`
- `ibm/granite-ttm-1024-96-r2`
- `ibm/granite-ttm-1536-96-r2`

---

## How to Change the Model

### Option 1: Update .env file
```env
WATSONX_MODEL=meta-llama/llama-3-3-70b-instruct
```

### Option 2: Update settings.py
```python
watsonx_model: str = "meta-llama/llama-3-3-70b-instruct"
```

---

## Model Selection Guide

### For Development/Testing:
✅ **ibm/granite-3-8b-instruct** (Current)
- Fast responses
- Low cost
- Good quality

### For Production:
✅ **meta-llama/llama-3-3-70b-instruct**
- Better reasoning
- More detailed feedback
- Higher quality evaluations

### For Budget-Conscious:
✅ **meta-llama/llama-3-1-8b**
- Similar to Granite
- Good balance
- Low cost

---

## Performance Comparison

| Model | Speed | Quality | Cost | Best For |
|-------|-------|---------|------|----------|
| granite-3-8b-instruct | ⚡⚡⚡ | ⭐⭐⭐ | 💰 | Development |
| llama-3-1-8b | ⚡⚡⚡ | ⭐⭐⭐ | 💰 | Testing |
| llama-3-3-70b-instruct | ⚡ | ⭐⭐⭐⭐⭐ | 💰💰💰 | Production |
| mistral-large-2512 | ⚡⚡ | ⭐⭐⭐⭐ | 💰💰 | Enterprise |

---

## Deprecated Models

❌ **ibm/granite-13b-chat-v2** - No longer supported
- Use `ibm/granite-3-8b-instruct` instead

---

## Testing Different Models

To test different models, simply update the `WATSONX_MODEL` in your `.env` file and restart the backend:

```bash
# Stop the server (Ctrl+C)
# Edit .env file
# Restart
python main.py
```

---

## Model-Specific Considerations

### Granite Models
- Optimized for IBM Cloud
- Best integration
- Consistent performance

### Llama Models
- Open source
- Strong reasoning
- Good for complex tasks

### Mistral Models
- European alternative
- Good multilingual support
- Balanced performance

---

## Recommendations by Use Case

### Viva Question Generation:
1. `ibm/granite-3-8b-instruct` ⭐
2. `meta-llama/llama-3-1-8b`
3. `mistralai/mistral-small-3-1-24b-instruct-2503`

### Answer Evaluation:
1. `meta-llama/llama-3-3-70b-instruct` ⭐
2. `mistral-large-2512`
3. `ibm/granite-3-8b-instruct`

### Follow-up Questions:
1. `ibm/granite-3-8b-instruct` ⭐
2. `meta-llama/llama-3-1-8b`
3. `meta-llama/llama-3-3-70b-instruct`

---

## Cost Optimization

To minimize costs:
1. Use **granite-3-8b-instruct** for all operations
2. Limit max_tokens to 200-300
3. Cache generated questions
4. Limit sessions to 5 questions max

---

## Need Help?

If you encounter model-related errors:
1. Check the model name is exactly as listed above
2. Verify your watsonx.ai instance has access to the model
3. Check IBM Cloud service status
4. Try an alternative model from the recommended list

---

**Last Updated**: 2026-05-03  
**Current Default**: `ibm/granite-3-8b-instruct`