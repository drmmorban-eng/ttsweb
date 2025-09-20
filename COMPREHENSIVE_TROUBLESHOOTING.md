# Comprehensive Troubleshooting Guide for Edge TTS Network Issues

## Diagnostic Results
Your network test shows that:
- ✅ DNS resolution is working
- ✅ Socket connections are working
- ✅ SSL connections are working
- ✅ Edge TTS library is functioning properly

This means the issue is likely environment-specific rather than a general network problem.

## Possible Causes

### 1. Environment Differences
The error might occur in a different environment than where you ran the test:
- Different network (e.g., PythonAnywhere vs. local)
- Different Python environment
- Different firewall/proxy settings

### 2. Timing Issues
Network connectivity might be intermittent:
- Temporary network outages
- Rate limiting by Microsoft's services
- DNS caching issues

### 3. Deployment Environment Restrictions
If deploying on platforms like PythonAnywhere free tier:
- Outbound network restrictions
- Specific IP whitelisting requirements

## Troubleshooting Steps

### Step 1: Verify the Error Context
Determine exactly when and where the error occurs:
- Is it during development or deployment?
- Is it on your local machine or a hosting platform?
- Does it happen consistently or intermittently?

### Step 2: Test in the Same Environment
Run the network test in the exact same environment where the error occurs:
```bash
python network_test.py
```

### Step 3: Check Platform-Specific Restrictions
If using PythonAnywhere:
- Free accounts have outbound network restrictions
- Paid accounts have full outbound access
- Consider upgrading if using the free tier

### Step 4: Implement Retry Logic
The updated application now includes better error handling and fallback engines.

### Step 5: Check System Resources
Ensure sufficient:
- Memory
- CPU
- Network bandwidth

## Solutions by Environment

### Local Development
1. Ensure stable internet connection
2. Check firewall settings
3. Try using a different network (e.g., mobile hotspot)
4. Clear DNS cache:
   ```bash
   # Windows
   ipconfig /flushdns
   
   # macOS/Linux
   sudo dscacheutil -flushcache
   ```

### PythonAnywhere Deployment
1. Upgrade to paid account for unrestricted outbound access
2. Use fallback TTS engines (gTTS or pyttsx3)
3. Check PythonAnywhere's outbound network documentation

### Other Hosting Platforms
1. Verify outbound network access to:
   - Host: `api.msedgeservices.com`
   - Port: `443` (HTTPS)
2. Check platform-specific network restrictions
3. Contact platform support if needed

## Fallback Engine Usage

The application now automatically tries these engines in order:
1. **edge-tts** (primary, requires network)
2. **gTTS** (fallback, requires network but different endpoints)
3. **pyttsx3** (offline fallback)

To install fallback engines:
```bash
pip install gtts pyttsx3
```

## Advanced Debugging

### Enable Detailed Logging
Add this to your application to get more detailed error information:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test Specific Components
Test edge-tts directly:
```python
import asyncio
import edge_tts

async def test():
    voices = await edge_tts.list_voices()
    print(f"Found {len(voices)} voices")

asyncio.run(test())
```

## Prevention Strategies

### 1. Implement Retry Logic
Add retry mechanisms for transient network failures:
```python
import time
import random

def retry_with_backoff(func, max_retries=3):
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise e
            wait_time = (2 ** attempt) + random.uniform(0, 1)
            time.sleep(wait_time)
```

### 2. Use Connection Pooling
For high-traffic applications, consider connection pooling to manage network resources efficiently.

### 3. Monitor Network Health
Implement health checks to detect network issues before they affect users.

## Contact Support
If issues persist:
1. Document the exact error message
2. Note when and where it occurs
3. Include results from network_test.py
4. Contact your hosting platform's support team