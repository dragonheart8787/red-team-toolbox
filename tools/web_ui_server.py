#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
滲透測試工具套件 Web UI 服務器
統一的圖形化界面，整合所有滲透測試功能
"""

from flask import Flask, render_template, request, jsonify, send_file
import os
import sys
import json
import threading
import time
from datetime import datetime
import subprocess
import importlib.util
import traceback
from werkzeug.serving import run_simple
import webbrowser

# 添加當前目錄到 Python 路徑
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)
app.secret_key = 'penetration_testing_toolkit_2024'

class PenetrationTestingUI:
    def __init__(self):
        self.current_tasks = {}
        self.task_results = {}
        self.task_counter = 0
        
        # 工具模組映射
        self.tools = {
                'network_recon': {
                'name': '網路偵察',
                'description': '掃描目標網絡，識別開放端口和服務',
                'module': 'network_recon.py',
                'icon': '🌐',
                'category': 'basic                'category': 'basic'
            },
                'advanced_scanner': {
                'name': '進階掃描器',
                'description': '深度掃描目標系統漏洞',
                'module': 'advanced_scanner.py',
                'icon': '🔍',
                'category': 'basic                'category': 'basic'
            },
                'web_pentest': {
                'name': '網站滲透測試',
                'description': 'Web應用程序安全測試',
                'module': 'web_pentest_tools.py',
                'icon': '🌍',
                'category': 'web                'category': 'web'
            },
                'comprehensive_pentest': {
                'name': '綜合滲透測試',
                'description': '全面的滲透測試套件',
                'module': 'comprehensive_penetration_suite.py',
                'icon': '⚡',
                'category': 'advanced                'category': 'advanced'
            },
                'advanced_attack_chain': {
                'name': '高級攻擊鏈',
                'description': '完整的七階段攻擊鏈模擬',
                'module': 'advanced_attack_chain.py',
                'icon': '🔗',
                'category': 'advanced                'category': 'advanced'
                    },
                'web_shell_controller': {
                'name': 'Web Shell控制',
                'description': 'Web Shell檢測與後台控制',
                'module': 'web_shell_backdoor_controller.py',
                'icon': '🐚',
                'category': 'web                'category': 'web'
                    },
                'advanced_monitor': {
                'name': '進階監控',
                'description': '系統監控與威脅檢測',
                'module': 'advanced_monitor.py',
                'icon': '👁️',
                'category': 'monitor                'category': 'monitor'
                    },
                'advanced_process_monitor': {
                'name': '進階程式監控',
                'description': 'Process Monitor、Autoruns、SIEM監控',
                'module': 'advanced_process_monitor.py',
                'icon': '📊',
                'category': 'monitor                'category': 'monitor'
                    },
                'data_exfiltration': {
                'name': '資料外洩模擬',
                'description': '模擬資料竊取和外洩技術',
                'module': 'data_exfiltration.py',
                'icon': '📤',
                'category': 'advanced                'category': 'advanced'
                    },
                'lateral_movement': {
                'name': '橫向移動',
                'description': '網絡內部橫向移動技術',
                'module': 'lateral_movement.py',
                'icon': '↔️',
                'category': 'advanced                'category': 'advanced'
                    },
                'post_exploitation': {
                'name': '後滲透測試',
                'description': '獲得訪問權限後的操作',
                'module': 'post_exploitation.py',
                'icon': '🎯',
                'category': 'advanced                'category': 'advanced'
                    },
                'threat_analyzer': {
                'name': '威脅分析器',
                'description': '分析和檢測各種安全威脅',
                'module': 'threat_analyzer.py',
                'icon': '🔬',
                'category': 'analysis                'category': 'analysis'
                    },
                'malware_simulator': {
                'name': '惡意軟體模擬器',
                'description': '模擬各種惡意軟體行為',
                'module': 'malware_simulator.py',
                'icon': '🦠',
                'category': 'analysis                'category': 'analysis'
                    },
                'ai_attack_engine': {
                'name': 'AI攻擊引擎',
                'description': 'AI驅動的智能攻擊系統',
                'module': 'ai_attack_engine.py',
                'icon': '🤖',
                'category': 'ai                'category': 'ai'
                    },
                'ai_enhanced_pentest': {
                'name': 'AI增強滲透測試',
                'description': 'AI驅動的漏洞分析與攻擊模式識別',
                'module': 'ai_enhanced_pentest.py',
                'icon': '🧠',
                'category': 'ai                'category': 'ai'
                    },
                'quantum_crypto_breaker': {
                'name': '量子密碼破解',
                'description': '量子計算機對傳統加密算法的攻擊模擬',
                'module': 'quantum_crypto_breaker.py',
                'icon': '⚛️',
                'category': 'quantum                'category': 'quantum'
                    },
                'social_engineering_attacks': {
                'name': '社交工程攻擊',
                'description': '釣魚攻擊、憑證竊取、社交工程技術',
                'module': 'social_engineering_attacks.py',
                'icon': '🎭',
                'category': 'social                'category': 'social'
                    },
                'dynamic_scanner': {
                'name': '動態掃描器',
                'description': '動態及手動掃描工具',
                'module': 'dynamic_manual_scanner.py',
                'icon': '🔧',
                'category': 'basic                'category': 'basic'
                    },
                'program_monitor': {
                'name': '程式監控',
                'description': '系統程式監控與分析',
                'module': 'program_monitor.py',
                'icon': '📈',
                'category': 'monitor'
            },
            'test_web_tool': {
                'name': '測試工具',
                'description': 'Web UI功能測試工具',
                'module': 'test_web_tool.py',
                'icon': '🧪',
                'category': 'basic'
            },
            'auto_website_hacking': {
                'name': '🌐 自動網站破解',
                'description': '完全自動化網站攻陷、權限獲取、數據竊取',
                'module': '自動網站破解系統.py',
                'icon': '🌐',
                'category': 'ultimate'
            },
            'auto_app_hacking': {
                'name': '📱 線上程式破解',
                'description': '自動破解線上應用程式、API、資料庫',
                'module': '線上程式自動破解系統.py',
                'icon': '📱',
                'category': 'ultimate'
            }
        }
        
    def run_tool_async(self, tool_id, target, task_id, options=None):
        """異步運行工具"""
        try:
            self.current_tasks[task_id] = {
                'tool': tool_id,
                'target': target,
                'status': 'running',
                'start_time': datetime.now(),
                'progress': 0
            }
            
            # 執行實際工具
            if tool_id in self.tools:
                module_file = self.tools[tool_id]['module']
                
                # 更新進度
                for i in range(0, 101, 10):
                    self.current_tasks[task_id]['progress'] = i
                    time.sleep(0.5)
                
                # 執行實際工具
                result = self.execute_tool(module_file, target, options)
                
                self.current_tasks[task_id]['status'] = 'completed'
                self.current_tasks[task_id]['end_time'] = datetime.now()
                self.task_results[task_id] = result
                
        except Exception as e:
            self.current_tasks[task_id]['status'] = 'error'
            self.current_tasks[task_id]['error'] = str(e)
            self.task_results[task_id] = {'error': str(e)}
    
    def execute_tool(self, module_file, target, options=None):
        """執行具體的工具模組"""
        try:
            # 檢查模組文件是否存在
            if not os.path.exists(module_file):
                return {'error': f'模組文件不存在: {module_file}'}
            
            # 準備執行參數
            cmd = [sys.executable, module_file, target]
            
            # 添加選項參數
            if options:
                if options.get('aggressive'):
                    cmd.append('--aggressive')
                if options.get('stealth'):
                    cmd.append('--stealth')
            
            # 執行工具
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                cwd=os.path.dirname(os.path.abspath(__file__))
            )
            
            # 等待執行完成（設置超時時間）
            try:
                stdout, stderr = process.communicate(timeout=300)  # 5分鐘超時
            except subprocess.TimeoutExpired:
                process.kill()
                return {'error': '工具執行超時'}
            
            # 檢查執行結果
            if process.returncode == 0:
                try:
                    # 嘗試解析JSON輸出
                    results = json.loads(stdout.strip())
                    return {
                'target': target,
                'module': module_file,
                'timestamp': datetime.now().isoformat(),
                'results': results,
                'stdout': stdout,
                'stderr': stderr
                    }
                except json.JSONDecodeError:
                    # 如果不是JSON格式，返回原始輸出
                    return {
                'target': target,
                'module': module_file,
                'timestamp': datetime.now().isoformat(),
                'results': {
                'output': stdout,
                    'status': 'completed                'status': 'completed'
                        },
                'stdout': stdout,
                'stderr': stderr
                    }
            else:
                return {
                'error': f'工具執行失敗: {stderr}',
                'returncode': process.returncode,
                'stdout': stdout,
                'stderr': stderr
                }
                
        except Exception as e:
            return {'error': f'執行工具時發生錯誤: {str(e)}'}

# 全局UI實例
ui = PenetrationTestingUI()

@app.route('/')
def index():
    """主頁面"""
    return render_template('index.html', tools=ui.tools)

@app.route('/api/tools')
def get_tools():
    """獲取所有工具列表"""
    return jsonify(ui.tools)

@app.route('/api/tools/<tool_id>')
def get_tool(tool_id):
    """獲取特定工具詳情"""
    if tool_id not in ui.tools:
        return jsonify({'error': '工具不存在'}), 404
    return jsonify(ui.tools[tool_id])

@app.route('/api/dashboard')
def get_dashboard_data():
    """獲取儀表板數據"""
    total_tasks = len(ui.current_tasks)
    running_tasks = len([t for t in ui.current_tasks.values() if t['status'] == 'running'])
    completed_tasks = len([t for t in ui.current_tasks.values() if t['status'] == 'completed'])
    error_tasks = len([t for t in ui.current_tasks.values() if t['status'] == 'error'])
    
    return jsonify({
                'totalTasks': total_tasks,
                'runningTasks': running_tasks,
                'completedTasks': completed_tasks,
                'errorTasks': error_tasks
    })

@app.route('/api/quick_scan', methods=['POST'])
def quick_scan():
    """快速掃描API"""
    data = request.json
    target = data.get('target')
    
    if not target:
        return jsonify({'success': False, 'error': '缺少目標地址'})
    
    # 創建快速掃描任務
    task_id = f"quick_scan_{ui.task_counter}"
    ui.task_counter += 1
    
    # 異步執行快速掃描
    thread = threading.Thread(
        target=ui.run_tool_async,
        args=('network_recon', target, task_id, {'quick': True})
    )
    thread.daemon = True
    thread.start()
    
    return jsonify({
                'success': True,
                'task_id': task_id,
        'message': '快速掃描已開始                'message': '快速掃描已開始'
    })

@app.route('/api/run_tool', methods=['POST'])
def run_tool():
    """運行指定工具"""
    data = request.json
    tool_id = data.get('tool_id')
    target = data.get('target')
    options = data.get('options', {})
    
    if not tool_id or not target:
        return jsonify({'error': '缺少必要參數'}), 400
    
    if tool_id not in ui.tools:
        return jsonify({'error': '工具不存在'}), 404
    
    # 生成任務ID
    ui.task_counter += 1
    task_id = f"task_{ui.task_counter}"
    
    # 異步執行工具
    thread = threading.Thread(
        target=ui.run_tool_async,
        args=(tool_id, target, task_id, options)
    )
    thread.daemon = True
    thread.start()
    
    return jsonify({
                'task_id': task_id,
                'status': 'started',
        'message': f'開始執行 {ui.tools[tool_id]["name"]}                'message': f'開始執行 {ui.tools[tool_id]["name"]}'
    })

@app.route('/api/task_status/<task_id>')
def get_task_status(task_id):
    """獲取任務狀態"""
    if task_id not in ui.current_tasks:
        return jsonify({'error': '任務不存在'}), 404
    
    task = ui.current_tasks[task_id]
    response = {
                'task_id': task_id,
                'status': task['status'],
                'progress': task['progress'],
                'tool': task['tool'],
                'target': task['target'],
                'start_time': task['start_time'].isoformat()
    }
    
    if task['status'] == 'completed':
        response['end_time'] = task['end_time'].isoformat()
        response['results'] = ui.task_results.get(task_id, {})
    elif task['status'] == 'error':
        response['error'] = task.get('error', '未知錯誤')
    
    return jsonify(response)

@app.route('/api/tasks')
def get_all_tasks():
    """獲取所有任務"""
    tasks = []
    for task_id, task in ui.current_tasks.items():
        task_info = {
                'task_id': task_id,
                'tool': task['tool'],
                'tool_name': ui.tools[task['tool']]['name'],
                'target': task['target'],
                'status': task['status'],
                'progress': task['progress'],
                'start_time': task['start_time'].isoformat()
        }
        
        if task['status'] == 'completed':
            task_info['end_time'] = task['end_time'].isoformat()
        elif task['status'] == 'error':
            task_info['error'] = task.get('error', '未知錯誤')
            
        tasks.append(task_info)
    
    return jsonify(tasks)

@app.route('/api/results/<task_id>')
def get_task_results(task_id):
    """獲取任務結果"""
    if task_id not in ui.task_results:
        return jsonify({'error': '結果不存在'}), 404
    
    return jsonify(ui.task_results[task_id])

@app.route('/dashboard')
def dashboard():
    """儀表板頁面"""
    return render_template('dashboard.html')

@app.route('/tools/<tool_id>')
def tool_detail(tool_id):
    """工具詳細頁面"""
    if tool_id not in ui.tools:
        return "工具不存在", 404
    
    return render_template('tool_detail.html', tool_id=tool_id, tool=ui.tools[tool_id])

@app.route('/results')
def results_page():
    """結果頁面"""
    return render_template('results.html')

if __name__ == '__main__':
    # 創建模板目錄
    template_dir = os.path.join(os.path.dirname(__file__), 'templates')
    static_dir = os.path.join(os.path.dirname(__file__), 'static')
    
    if not os.path.exists(template_dir):
        os.makedirs(template_dir)
    if not os.path.exists(static_dir):
        os.makedirs(static_dir)
    
    print("🚀 滲透測試工具套件 Web UI 啟動中...")
    print("📍 服務地址: http://localhost:5000")
    print("⚠️  警告: 此工具僅供授權測試使用！")
    
    # 自動打開瀏覽器
    threading.Timer(1.5, lambda: webbrowser.open('http://localhost:5000')).start()
    
    # 啟動Flask服務器
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)