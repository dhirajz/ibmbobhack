# 🔧 IBM Services Setup Guide
## watsonx.ai & Cloudant Configuration

This guide walks you through setting up the required IBM Cloud services for the Adaptive Viva Examiner project.

---

## 📋 Prerequisites

- IBM Cloud account (free tier available)
- Credit card for verification (free tier won't be charged)
- Email verification completed

---

## 🚀 Quick Setup Checklist

- [ ] Create IBM Cloud account
- [ ] Setup IBM watsonx.ai instance
- [ ] Setup IBM Cloudant database
- [ ] Configure environment variables
- [ ] Test connections

---

## 1️⃣ IBM Cloud Account Setup

### Step 1: Create Account
1. Go to [IBM Cloud](https://cloud.ibm.com/registration)
2. Sign up with your email
3. Verify your email address
4. Complete profile setup

### Step 2: Access Console
1. Login to [IBM Cloud Console](https://cloud.ibm.com/)
2. You'll see the dashboard with available services

---

## 2️⃣ IBM watsonx.ai Setup

### Step 1: Create watsonx.ai Instance

1. **Navigate to Catalog**
   - Click "Catalog" in the top menu
   - Search for "watsonx.ai" or navigate to AI/Machine Learning section

2. **Create Service**
   - Click on "watsonx.ai"
   - Select pricing plan:
     - **Lite Plan** (Free): Good for development and testing
     - **Essentials Plan**: For production use
   - Choose region: `Dallas (us-south)` or closest to you
   - Give it a name: `viva-examiner-watsonx`
   - Click "Create"

3. **Wait for Provisioning**
   - Service creation takes 2-5 minutes
   - You'll see a notification when ready

### Step 2: Get API Credentials

1. **Access Service Credentials**
   - Go to your watsonx.ai instance
   - Click "Service credentials" in left menu
   - Click "New credential"
   - Name it: `viva-examiner-creds`
   - Role: `Manager`
   - Click "Add"

2. **Copy Credentials**
   - Click "View credentials" (eye icon)
   - You'll see JSON with:
     ```json
     {
       "apikey": "your-api-key-here",
       "url": "https://us-south.ml.cloud.ibm.com"
     }
     ```
   - **Save these securely!**

### Step 3: Create watsonx.ai Project

1. **Access watsonx.ai Platform**
   - From your service instance, click "Launch watsonx.ai"
   - Or go directly to [watsonx.ai](https://dataplatform.cloud.ibm.com/wx/home)

2. **Create New Project**
   - Click "Create project"
   - Select "Create an empty project"
   - Name: `Viva Examiner`
   - Description: `AI-powered adaptive viva examination system`
   - Click "Create"

3. **Get Project ID**
   - Open your project
   - Click "Manage" tab
   - Copy the "Project ID" (looks like: `12345678-1234-1234-1234-123456789abc`)
   - **Save this!**

### Step 4: Select Model

**Recommended Models**:

1. **IBM Granite 13B Chat v2** (Recommended for hackathon)
   - Model ID: `ibm/granite-13b-chat-v2`
   - Pros: Fast, cost-effective, good for structured tasks
   - Best for: Question generation, evaluation

2. **Meta Llama 2 70B Chat**
   - Model ID: `meta-llama/llama-2-70b-chat`
   - Pros: More powerful, better reasoning
   - Cons: Higher cost, slower
   - Best for: Complex evaluations

**For this project, use Granite 13B Chat v2** to optimize credits.

### Step 5: Test Connection

```python
# test_watsonx.py
from ibm_watson_machine_learning.foundation_models import Model
from ibm_watson_machine_learning.metanames import GenTextParamsMetaNames as GenParams

credentials = {
    "url": "https://us-south.ml.cloud.ibm.com",
    "apikey": "YOUR_API_KEY_HERE"
}

project_id = "YOUR_PROJECT_ID_HERE"

model = Model(
    model_id="ibm/granite-13b-chat-v2",
    params={
        GenParams.MAX_NEW_TOKENS: 200,
        GenParams.TEMPERATURE: 0.7,
    },
    credentials=credentials,
    project_id=project_id
)

# Test generation
response = model.generate_text("What is a database?")
print("Response:", response)
print("✅ watsonx.ai connection successful!")
```

---

## 3️⃣ IBM Cloudant Setup

### Step 1: Create Cloudant Instance

1. **Navigate to Catalog**
   - In IBM Cloud Console, click "Catalog"
   - Search for "Cloudant"
   - Or go to Databases → Cloudant

2. **Create Service**
   - Click "Cloudant"
   - Select pricing plan:
     - **Lite Plan** (Free): 1GB storage, 20 lookups/sec
     - **Standard Plan**: For production
   - Choose region: Same as watsonx.ai
   - Instance name: `viva-examiner-db`
   - Authentication: `IAM and legacy credentials`
   - Click "Create"

3. **Wait for Provisioning**
   - Takes 1-2 minutes
   - You'll get a notification when ready

### Step 2: Get Cloudant Credentials

1. **Create Service Credentials**
   - Go to your Cloudant instance
   - Click "Service credentials"
   - Click "New credential"
   - Name: `viva-examiner-db-creds`
   - Role: `Manager`
   - Click "Add"

2. **Copy Credentials**
   - Click "View credentials"
   - You'll see:
     ```json
     {
       "apikey": "your-cloudant-api-key",
       "host": "your-instance.cloudantnosqldb.appdomain.cloud",
       "url": "https://your-instance.cloudantnosqldb.appdomain.cloud",
       "username": "your-username"
     }
     ```
   - **Save these securely!**

### Step 3: Create Databases

1. **Access Cloudant Dashboard**
   - From your Cloudant instance, click "Launch Dashboard"
   - Or use the URL from credentials

2. **Create Databases**
   - Click "Create Database" (top right)
   - Create these three databases:
     
     **Database 1**: `viva_sessions`
     - Name: `viva_sessions`
     - Partitioned: No
     - Click "Create"
     
     **Database 2**: `viva_questions`
     - Name: `viva_questions`
     - Partitioned: No
     - Click "Create"
     
     **Database 3**: `viva_results`
     - Name: `viva_results`
     - Partitioned: No
     - Click "Create"

### Step 4: Test Connection

```python
# test_cloudant.py
from cloudant.client import Cloudant

# Your credentials
username = "YOUR_USERNAME"
api_key = "YOUR_API_KEY"
url = "https://your-instance.cloudantnosqldb.appdomain.cloud"

# Connect
client = Cloudant.iam(
    username,
    api_key,
    connect=True,
    url=url
)

# Test connection
print("Connected to Cloudant!")
print("Databases:", client.all_dbs())

# Test write
db = client['viva_sessions']
test_doc = {
    '_id': 'test-session-001',
    'test': True,
    'message': 'Connection successful!'
}
db.create_document(test_doc)
print("✅ Cloudant connection successful!")

# Cleanup
db['test-session-001'].delete()
client.disconnect()
```

---

## 4️⃣ Environment Configuration

### Step 1: Create .env File

Create a `.env` file in your backend directory:

```bash
# backend/.env

# ============================================
# IBM watsonx.ai Configuration
# ============================================
WATSONX_API_KEY=your_watsonx_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_MODEL=ibm/granite-13b-chat-v2

# Model Parameters
WATSONX_MAX_TOKENS=300
WATSONX_TEMPERATURE=0.7
WATSONX_TOP_P=1.0
WATSONX_TOP_K=50

# ============================================
# IBM Cloudant Configuration
# ============================================
CLOUDANT_URL=https://your-instance.cloudantnosqldb.appdomain.cloud
CLOUDANT_API_KEY=your_cloudant_api_key_here
CLOUDANT_USERNAME=your_cloudant_username_here

# Database Names
CLOUDANT_DB_SESSIONS=viva_sessions
CLOUDANT_DB_QUESTIONS=viva_questions
CLOUDANT_DB_RESULTS=viva_results

# ============================================
# Application Configuration
# ============================================
BACKEND_PORT=8000
FRONTEND_PORT=3000
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

# Session Configuration
MAX_QUESTIONS_PER_SESSION=5
SESSION_TIMEOUT_MINUTES=30
ENABLE_QUESTION_CACHE=true

# ============================================
# Development Settings
# ============================================
DEBUG=true
LOG_LEVEL=INFO
```

### Step 2: Create Frontend .env

Create `.env` file in frontend directory:

```bash
# frontend/.env

VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=Adaptive Viva Examiner
```

### Step 3: Secure Your Credentials

**IMPORTANT**: Never commit `.env` files to git!

Add to `.gitignore`:
```
# Environment variables
.env
.env.local
.env.*.local

# Credentials
*credentials*.json
*secrets*.json
```

---

## 5️⃣ Verification Checklist

### ✅ watsonx.ai Verification

- [ ] Service instance created
- [ ] API key obtained
- [ ] Project ID obtained
- [ ] Model selected (Granite 13B Chat v2)
- [ ] Test script runs successfully
- [ ] Can generate text responses

### ✅ Cloudant Verification

- [ ] Service instance created
- [ ] Credentials obtained
- [ ] Three databases created:
  - [ ] viva_sessions
  - [ ] viva_questions
  - [ ] viva_results
- [ ] Test script runs successfully
- [ ] Can read/write documents

### ✅ Environment Configuration

- [ ] Backend .env file created
- [ ] Frontend .env file created
- [ ] All credentials filled in
- [ ] .gitignore updated
- [ ] No credentials in version control

---

## 6️⃣ Cost Management

### Free Tier Limits

**watsonx.ai Lite Plan**:
- Limited API calls per month
- Suitable for development and testing
- Monitor usage in IBM Cloud dashboard

**Cloudant Lite Plan**:
- 1 GB storage
- 20 lookups/second
- 10 writes/second
- Sufficient for hackathon

### Optimization Tips

1. **Cache Questions**: Store generated questions in Cloudant
2. **Limit Sessions**: Cap at 5 questions per session
3. **Batch Operations**: Group database operations
4. **Monitor Usage**: Check IBM Cloud dashboard regularly
5. **Use Granite Model**: More cost-effective than Llama

### Usage Monitoring

```python
# Check your usage
# Go to: IBM Cloud Console → Billing and usage → Usage
# Monitor:
# - watsonx.ai API calls
# - Cloudant read/write operations
# - Storage usage
```

---

## 7️⃣ Troubleshooting

### Common Issues

**Issue 1: Authentication Failed**
```
Error: 401 Unauthorized
```
**Solution**:
- Verify API key is correct
- Check if credentials are expired
- Ensure IAM authentication is enabled

**Issue 2: Project Not Found**
```
Error: Project ID not found
```
**Solution**:
- Verify project ID is correct
- Ensure project is in the same region as service
- Check project permissions

**Issue 3: Database Connection Failed**
```
Error: Connection refused
```
**Solution**:
- Check Cloudant URL is correct
- Verify network connectivity
- Ensure databases are created

**Issue 4: Rate Limit Exceeded**
```
Error: 429 Too Many Requests
```
**Solution**:
- Implement request throttling
- Add caching layer
- Upgrade to paid plan if needed

### Getting Help

1. **IBM Cloud Support**
   - Free tier: Community support
   - Paid plans: Ticket support
   - [Support Center](https://cloud.ibm.com/unifiedsupport/supportcenter)

2. **Documentation**
   - [watsonx.ai Docs](https://www.ibm.com/docs/en/watsonx-as-a-service)
   - [Cloudant Docs](https://cloud.ibm.com/docs/Cloudant)

3. **Community**
   - [IBM Developer Community](https://community.ibm.com/)
   - Stack Overflow: Tag `ibm-cloud`

---

## 8️⃣ Security Best Practices

### Credential Management

1. **Never hardcode credentials**
   ```python
   # ❌ BAD
   api_key = "abc123xyz"
   
   # ✅ GOOD
   api_key = os.getenv("WATSONX_API_KEY")
   ```

2. **Use environment variables**
   - Store in `.env` files
   - Load with `python-dotenv`
   - Never commit to git

3. **Rotate credentials regularly**
   - Generate new API keys monthly
   - Delete old credentials
   - Update .env files

### Access Control

1. **Principle of Least Privilege**
   - Use minimum required permissions
   - Create separate credentials for dev/prod
   - Limit credential scope

2. **Monitor Access**
   - Review access logs regularly
   - Set up alerts for unusual activity
   - Track API usage

---

## 9️⃣ Next Steps

Now that your IBM services are configured:

1. ✅ **Verify all credentials work**
   - Run test scripts
   - Check connections
   - Confirm database access

2. 📝 **Update configuration files**
   - Fill in .env files
   - Verify all values
   - Test application startup

3. 🚀 **Start development**
   - Begin with backend setup
   - Implement agents
   - Build frontend

4. 📊 **Monitor usage**
   - Check IBM Cloud dashboard
   - Track API calls
   - Optimize as needed

---

## 📞 Support Contacts

- **IBM Cloud Support**: [cloud.ibm.com/unifiedsupport](https://cloud.ibm.com/unifiedsupport)
- **watsonx.ai Documentation**: [ibm.com/docs/watsonx](https://www.ibm.com/docs/en/watsonx-as-a-service)
- **Cloudant Documentation**: [cloud.ibm.com/docs/Cloudant](https://cloud.ibm.com/docs/Cloudant)

---

**Setup Complete!** 🎉

You're now ready to build the Adaptive Viva Examiner system!