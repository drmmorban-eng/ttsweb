"""
Network connectivity test for Edge TTS services
This script helps diagnose connectivity issues with Microsoft's Edge TTS API
"""

import asyncio
import edge_tts
import socket
import ssl
import sys

def test_dns_resolution(hostname, port=443):
    """Test DNS resolution for a hostname"""
    try:
        print(f"Testing DNS resolution for {hostname}...")
        addr_info = socket.getaddrinfo(hostname, port)
        print(f"✓ DNS resolution successful. IP addresses: {[info[4][0] for info in addr_info]}")
        return True
    except Exception as e:
        print(f"✗ DNS resolution failed: {e}")
        return False

def test_socket_connection(hostname, port=443, timeout=10):
    """Test direct socket connection to a host"""
    try:
        print(f"Testing socket connection to {hostname}:{port}...")
        sock = socket.create_connection((hostname, port), timeout=timeout)
        sock.close()
        print("✓ Socket connection successful")
        return True
    except Exception as e:
        print(f"✗ Socket connection failed: {e}")
        return False

def test_ssl_connection(hostname, port=443, timeout=10):
    """Test SSL connection to a host"""
    try:
        print(f"Testing SSL connection to {hostname}:{port}...")
        context = ssl.create_default_context()
        with socket.create_connection((hostname, port), timeout=timeout) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                print(f"✓ SSL connection successful. Protocol: {ssock.version()}")
                return True
    except Exception as e:
        print(f"✗ SSL connection failed: {e}")
        return False

async def test_edge_tts_functionality():
    """Test edge-tts library functionality"""
    try:
        print("Testing edge-tts library...")
        # Test listing voices
        voices = await edge_tts.list_voices()
        print(f"✓ edge-tts working. Found {len(voices)} voices")
        
        # Test TTS generation with a short text
        communicate = edge_tts.Communicate("Hello, world!", "en-US-JennyNeural")
        audio_data = b""
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_data += chunk["data"]
        
        print(f"✓ TTS generation successful. Audio size: {len(audio_data)} bytes")
        return True
    except Exception as e:
        print(f"✗ edge-tts test failed: {e}")
        return False

async def main():
    """Main test function"""
    hostname = "api.msedgeservices.com"
    port = 443
    
    print("Edge TTS Network Connectivity Diagnostic")
    print("=" * 50)
    
    # Test DNS resolution
    dns_ok = test_dns_resolution(hostname, port)
    print()
    
    # If DNS works, test socket connection
    if dns_ok:
        socket_ok = test_socket_connection(hostname, port)
        print()
        
        # If socket works, test SSL
        if socket_ok:
            ssl_ok = test_ssl_connection(hostname, port)
            print()
            
            # If SSL works, test edge-tts
            if ssl_ok:
                edge_tts_ok = await test_edge_tts_functionality()
                print()
                
                if edge_tts_ok:
                    print("All tests passed! Edge TTS should work correctly.")
                else:
                    print("Edge TTS library is not working properly.")
            else:
                print("SSL connection failed. This may be due to firewall or proxy settings.")
        else:
            print("Socket connection failed. Check your network connectivity.")
    else:
        print("DNS resolution failed. Check your DNS settings or network connectivity.")
    
    print("\nTroubleshooting Tips:")
    print("- If DNS fails, try changing your DNS servers (e.g., 8.8.8.8, 1.1.1.1)")
    print("- If socket/SSL fails, check firewall/proxy settings")
    print("- If edge-tts fails but network tests pass, check the edge-tts installation")
    print("- On PythonAnywhere free tier, outbound network access may be restricted")

if __name__ == "__main__":
    asyncio.run(main())