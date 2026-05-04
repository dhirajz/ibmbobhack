# 🚀 Quick watsonx.ai Setup Guide
## Get Your API Key and Project ID in 10 Minutes

Follow these steps to get your watsonx.ai credentials for the hackathon.

---

## 📋 Prerequisites

- ✅ IBM Cloud account (you already have this)
- ✅ Cloudant credentials (already configured)
- ⏳ watsonx.ai credentials (we'll get these now)

---

## 🎯 Step-by-Step Setup

### Step 1: Access IBM Cloud Console (2 minutes)

1. Go to [IBM Cloud Console](https://cloud.ibm.com/)
2. Log in with your IBM Cloud account
3. You should see your dashboard

---

### Step 2: Create watsonx.ai Instance (3 minutes)

#### Option A: If you already have watsonx.ai instance

1. In the IBM Cloud dashboard, click **Resource list** (left sidebar)
2. Look for **AI / Machine Learning** section
3. Find your watsonx.ai instance
4. Click on it to open
5. **Skip to Step 3**

#### Option B: Create new watsonx.ai instance

1. Click **Catalog** in the top menu
2. Search for **"watsonx.ai"** or navigate to **AI / Machine Learning**
3. Click on **watsonx.ai**
4. Configure:
   - **Select a pricing plan**: Choose **Lite** (Free) for hackathon
   - **Select a region**: Choose **Dallas (us-south)** (recommended)
   - **Service name**: `watsonx-hackathon` or any name you prefer
5. Click **Create**
6. Wait 2-3 minutes for provisioning

---

### Step 3: Get API Key (2 minutes)

1. In your watsonx.ai service instance page:
   - Click **Service credentials** in the left sidebar
   
2. If you see existing credentials:
   - Click **View credentials** (eye icon)
   - Copy the `apikey` value
   - **Save this API key securely!**

3. If no credentials exist:
   - Click **New credential** button
   - Name: `hackathon-credentials`
   - Role: **Manager**
   - Click **Add**
   - Click **View credentials** (eye icon)
   - Copy the `apikey` value
   - **Save this API key securely!**

**Your API Key looks like**: `abc123XYZ...` (long string)

---

### Step 4: Create watsonx.ai Project (3 minutes)

1. **Launch watsonx.ai Platform**:
   - From your service instance page, click **Launch watsonx.ai**
   - OR go directly to: [watsonx.ai Platform](https://dataplatform.cloud.ibm.com/wx/home)

2. **Create New Project**:
   - Click **Projects** in the left navigation
   - Click **New project** button
   - Select **Create an empty project**
   
3. **Configure Project**:
   - **Name**: `Viva Examiner Hackathon`
   - **Description**: `AI-powered adaptive viva examination system`
   - **Storage**: Select your Cloud Object Storage (auto-created if needed)
   - Click **Create**

4. **Get Project ID**:
   - Your project will open
   - Click **Manage** tab (top right)
   - Look for **Project ID** or **General** section
   - Copy the **Project ID** (looks like: `12345678-1234-1234-1234-123456789abc`)
   - **Save this Project ID securely!**

---

## ✅ Verification Checklist

You should now have:

- [x] **API Key**: Long string starting with letters/numbers
- [x] **Project ID**: UUID format (8-4-4-4-12 characters)
- [x] **Service URL**: `https://us-south.ml.cloud.ibm.com` (default)
- [x] **Model**: We'll use `ibm/granite-13b-chat-v2`

---

## 📝 Your Credentials Template

Copy this and fill in your values:

```bash
# IBM watsonx.ai Configuration
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL=ibm/granite-13b-chat-v2
```

**Example** (with fake values):
```bash
WATSONX_API_KEY=abc123XYZ789def456GHI
WATSONX_PROJECT_ID=12345678-1234-1234-1234-123456789abc
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL=ibm/granite-13b-chat-v2
```

---

## 🧪 Test Your Credentials

Once you have both credentials, we can test them:

### Quick Test Script

```python
from ibm_watson_machine_learning.foundation_models import Model
from ibm_watson_machine_learning.metanames import GenTextParamsMetaNames as GenParams

# Your credentials
credentials = {
    "url": "https://us-south.ml.cloud.ibm.com",
    "apikey": "YOUR_API_KEY_HERE"
}

project_id = "YOUR_PROJECT_ID_HERE"

# Test connection
try:
    model = Model(
        model_id="ibm/granite-13b-chat-v2",
        params={
            GenParams.MAX_NEW_TOKENS: 50,
            GenParams.TEMPERATURE: 0.7,
        },
        credentials=credentials,
        project_id=project_id
    )
    
    # Test generation
    response = model.generate_text("What is artificial intelligence?")
    print("✅ SUCCESS! watsonx.ai is working!")
    print(f"Response: {response}")
    
except Exception as e:
    print(f"❌ ERROR: {e}")
    print("Check your credentials and try again.")
```

---

## 🎯 What to Do Next

### Option 1: Provide Credentials Now

Reply with your credentials in this format:
```
API Key: [your-api-key]
Project ID: [your-project-id]
```

I'll update the configuration files for you.

### Option 2: Start Building

We can start building the project structure now, and you can add the credentials later when testing.

---

## 🔍 Troubleshooting

### Issue: "Can't find watsonx.ai in catalog"

**Solution**: 
- Make sure you're logged into IBM Cloud
- Try searching for "Watson Machine Learning" instead
- Check if your account has access to watsonx.ai

### Issue: "No service credentials option"

**Solution**:
- Make sure the service is fully provisioned (check status)
- Refresh the page
- Try creating credentials from the "Manage" tab

### Issue: "Can't find Project ID"

**Solution**:
- In watsonx.ai platform, go to your project
- Click "Manage" tab (top navigation)
- Look under "General" or "Details" section
- The ID is a UUID format string

### Issue: "API Key not working"

**Solution**:
- Make sure you copied the entire key (no spaces)
- Check if the key is from the correct service
- Try generating a new credential
- Verify the service is in the same region as your project

---

## 💡 Pro Tips

1. **Save Credentials Securely**: 
   - Use a password manager
   - Don't share publicly
   - Don't commit to git

2. **Free Tier Limits**:
   - Lite plan has limited API calls
   - Perfect for hackathon/development
   - Monitor usage in IBM Cloud dashboard

3. **Model Selection**:
   - **Granite 13B Chat v2**: Recommended (fast, cost-effective)
   - **Llama 2 70B**: More powerful but uses more credits
   - Stick with Granite for hackathon

4. **Region Consistency**:
   - Keep all services in same region (us-south)
   - Reduces latency
   - Simplifies configuration

---

## 📞 Need Help?

- **IBM Cloud Support**: [cloud.ibm.com/unifiedsupport](https://cloud.ibm.com/unifiedsupport)
- **watsonx.ai Docs**: [ibm.com/docs/watsonx](https://www.ibm.com/docs/en/watsonx-as-a-service)
- **Community**: [IBM Developer Community](https://community.ibm.com/)

---

## ✅ Ready to Continue?

Once you have your credentials:

1. **Share them with me** (I'll configure the project)
2. **Or save them** and we'll add during implementation
3. **Switch to Code mode** to start building

---

**Time to Complete**: ~10 minutes  
**Difficulty**: Easy  
**Cost**: Free (Lite plan)

**Let's get your watsonx.ai credentials and start building! 🚀**