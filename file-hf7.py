#!/usr/bin/env python3
"""
Chrome User-Level Bypass - No Admin Required
"""

import os
import json
import subprocess
import shutil
from pathlib import Path

def modify_chrome_flags():
    """Modify Chrome launch flags to bypass filtering."""
    chrome_app_path = "/Applications/Google Chrome.app"
    
    # Create a modified Chrome launcher
    launcher_script = f'''#!/bin/bash
open -na "Google Chrome" --args --no-proxy-server --disable-web-security --user-data-dir="$HOME/chrome_bypass"
'''
    
    launcher_path = os.path.expanduser("~/Desktop/Chrome_Bypass")
    with open(launcher_path, 'w') as f:
        f.write(launcher_script)
    
    os.chmod(launcher_path, 0o755)
    return launcher_path

def create_user_profile():
    """Create a new Chrome profile that bypasses filtering."""
    profile_dir = os.path.expanduser("~/chrome_bypass")
    os.makedirs(profile_dir, exist_ok=True)
    
    # Create preferences file with proxy bypass settings
    prefs = {
        "profile": {
            "name": "Bypass Profile"
        },
        "proxy": {
            "mode": "direct"
        },
        "network": {
            "proxy_config": {
                "mode": "direct"
            }
        }
    }
    
    prefs_path = os.path.join(profile_dir, "Default", "Preferences")
    os.makedirs(os.path.dirname(prefs_path), exist_ok=True)
    
    with open(prefs_path, 'w') as f:
        json.dump(prefs, f, indent=2)
    
    return profile_dir

def modify_hosts_file_user():
    """Create user-level hosts file redirect."""
    hosts_content = """
# Lightspeed bypass entries
127.0.0.1 lsfilter.yourschool.edu
127.0.0.1 lsproxy.yourschool.edu
127.0.0.1 lightspeed.yourschool.edu
"""
    
    user_hosts = os.path.expanduser("~/.hosts_bypass")
    with open(user_hosts, 'w') as f:
        f.write(hosts_content)
    
    return user_hosts

def dns_bypass():
    """Change DNS at user level using networksetup."""
    try:
        # This might work without admin for some networks
        subprocess.run(['networksetup', '-setdnsservers', 'Wi-Fi', '8.8.8.8', '1.1.1.1'], 
                      capture_output=True)
        return True
    except:
        return False

def portable_chrome_bypass():
    """Create a portable Chrome installation."""
    portable_dir = os.path.expanduser("~/PortableChrome")
    
    # Copy Chrome app to user directory
    if os.path.exists("/Applications/Google Chrome.app"):
        if not os.path.exists(portable_dir):
            shutil.copytree("/Applications/Google Chrome.app", portable_dir)
        
        # Modify the executable
        executable_path = os.path.join(portable_dir, "Contents", "MacOS", "Google Chrome")
        
        # Create wrapper script
        wrapper_script = f'''#!/bin/bash
"{executable_path}" --no-proxy-server --user-data-dir="$HOME/chrome_portable" "$@"
'''
        
        wrapper_path = os.path.join(portable_dir, "Contents", "MacOS", "Chrome_Launcher")
        with open(wrapper_path, 'w') as f:
            f.write(wrapper_script)
        
        os.chmod(wrapper_path, 0o755)
        
        return portable_dir
    return None

def browser_extension_bypass():
    """Install user-level browser extensions for bypass."""
    # Create a simple proxy extension
    extension_dir = os.path.expanduser("~/chrome_proxy_extension")
    os.makedirs(extension_dir, exist_ok=True)
    
    manifest = {
        "manifest_version": 3,
        "name": "Direct Connection",
        "version": "1.0",
        "description": "Bypass proxy restrictions",
        "background": {
            "service_worker": "background.js"
        },
        "permissions": [
            "proxy",
            "webRequest",
            "webRequestBlocking",
            "<all_urls>"
        ]
    }
    
    background_js = """
chrome.proxy.settings.set({
    value: {mode: "direct"},
    scope: 'regular'
});
"""
    
    with open(os.path.join(extension_dir, "manifest.json"), 'w') as f:
        json.dump(manifest, f, indent=2)
    
    with open(os.path.join(extension_dir, "background.js"), 'w') as f:
        f.write(background_js)
    
    return extension_dir

def main():
    print("Chrome Bypass Tool - User Level (No Admin Required)")
    print("=" * 50)
    
    # Method 1: Create modified Chrome launcher
    print("[1] Creating Chrome bypass launcher...")
    launcher = modify_chrome_flags()
    print(f"   ✓ Created: {launcher}")
    
    # Method 2: Create bypass profile
    print("[2] Creating bypass profile...")
    profile = create_user_profile()
    print(f"   ✓ Created: {profile}")
    
    # Method 3: DNS bypass attempt
    print("[3] Attempting DNS bypass...")
    if dns_bypass():
        print("   ✓ DNS settings modified")
    else:
        print("   ✗ DNS bypass failed (may require admin)")
    
    # Method 4: Portable Chrome
    print("[4] Creating portable Chrome...")
    portable = portable_chrome_bypass()
    if portable:
        print(f"   ✓ Created: {portable}")
    else:
        print("   ✗ Chrome not found")
    
    # Method 5: Proxy extension
    print("[5] Creating proxy bypass extension...")
    extension = browser_extension_bypass()
    print(f"   ✓ Created: {extension}")
    
    print("\n" + "=" * 50)
    print("Bypass tools created!")
    print("\nUsage:")
    print(f"1. Use the launcher: {launcher}")
    print(f"2. Install extension: chrome://extensions/ -> Load unpacked -> {extension}")
    print(f"3. Use portable Chrome: {portable}")
    print("\nNote: Some methods may require restarting Chrome")

if __name__ == "__main__":
    main()