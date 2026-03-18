#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧠 AI增強決策引擎 - 專業紅隊技術平台
版本: 1.0
功能: AI驅動決策、智能攻擊規劃、自動化策略生成、實時適應
"""

import os
import sys
import json
import time
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
import threading
import asyncio
import queue
import pickle

# 機器學習和AI模組
try:
    from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler, LabelEncoder
    from sklearn.metrics import classification_report, accuracy_score
    from sklearn.cluster import KMeans
    from sklearn.decomposition import PCA
    import joblib
    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Dense, LSTM, Dropout, Conv1D, MaxPooling1D
    DL_AVAILABLE = True
except ImportError:
    DL_AVAILABLE = False

try:
    import openai
    from transformers import pipeline, AutoTokenizer, AutoModel
    import torch
    LLM_AVAILABLE = True
except ImportError:
    LLM_AVAILABLE = False

# 自定義模組
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn

console = Console()

@dataclass
class AttackContext:
    """攻擊上下文結構"""
    target_id: str
    target_type: str
    network_environment: str
    security_controls: List[str]
    attack_surface: Dict[str, Any]
    time_constraints: int
    stealth_requirements: str
    success_criteria: List[str]
    historical_data: Dict[str, Any]

@dataclass
class DecisionNode:
    """決策節點結構"""
    node_id: str
    decision_type: str
    input_data: Dict[str, Any]
    decision_logic: str
    confidence_score: float
    expected_outcome: Dict[str, Any]
    risk_assessment: Dict[str, float]

@dataclass
class AttackPlan:
    """攻擊計劃結構"""
    plan_id: str
    target_context: AttackContext
    attack_phases: List[Dict[str, Any]]
    decision_chain: List[DecisionNode]
    success_probability: float
    risk_level: str
    estimated_duration: int
    resource_requirements: Dict[str, Any]

class AIEnhancedDecisionEngine:
    """AI增強決策引擎"""
    
    def __init__(self):
        self.console = Console()
        self.ml_models = {}
        self.dl_models = {}
        self.decision_trees = {}
        self.attack_patterns = {}
        self.learning_data = []
        self.decision_queue = queue.Queue()
        self.is_learning = True
        
        # 初始化AI組件
        self._initialize_ml_models()
        self._initialize_dl_models()
        self._load_attack_patterns()
        
    def _initialize_ml_models(self):
        """初始化機器學習模型"""
        if not ML_AVAILABLE:
            self.console.print("⚠️ 機器學習庫未安裝，使用模擬模式", style="yellow")
            return
        
        try:
            # 攻擊成功率預測模型
            self.ml_models['attack_success'] = RandomForestClassifier(
                n_estimators=100,
                random_state=42,
                max_depth=10
            )
            
            # 目標分類模型
            self.ml_models['target_classification'] = GradientBoostingClassifier(
                n_estimators=100,
                learning_rate=0.1,
                random_state=42
            )
            
            # 風險評估模型
            self.ml_models['risk_assessment'] = RandomForestClassifier(
                n_estimators=50,
                random_state=42
            )
            
            # 攻擊技術推薦模型
            self.ml_models['technique_recommendation'] = GradientBoostingClassifier(
                n_estimators=200,
                learning_rate=0.05,
                random_state=42
            )
            
            self.console.print("✅ 機器學習模型初始化完成", style="green")
            
        except Exception as e:
            self.console.print(f"❌ 機器學習模型初始化失敗: {e}", style="red")
    
    def _initialize_dl_models(self):
        """初始化深度學習模型"""
        if not DL_AVAILABLE:
            self.console.print("⚠️ 深度學習庫未安裝，使用模擬模式", style="yellow")
            return
        
        try:
            # 行為分析模型
            self.dl_models['behavior_analysis'] = self._create_behavior_analysis_model()
            
            # 攻擊模式識別模型
            self.dl_models['pattern_recognition'] = self._create_pattern_recognition_model()
            
            # 決策優化模型
            self.dl_models['decision_optimization'] = self._create_decision_optimization_model()
            
            self.console.print("✅ 深度學習模型初始化完成", style="green")
            
        except Exception as e:
            self.console.print(f"❌ 深度學習模型初始化失敗: {e}", style="red")
    
    def _create_behavior_analysis_model(self):
        """創建行為分析模型"""
        model = Sequential([
            Dense(128, activation='relu', input_shape=(50,)),
            Dropout(0.3),
            Dense(64, activation='relu'),
            Dropout(0.3),
            Dense(32, activation='relu'),
            Dense(1, activation='sigmoid')
        ])
        
        model.compile(
            optimizer='adam',
            loss='binary_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def _create_pattern_recognition_model(self):
        """創建模式識別模型"""
        model = Sequential([
            Conv1D(64, 3, activation='relu', input_shape=(100, 1)),
            MaxPooling1D(2),
            Conv1D(32, 3, activation='relu'),
            MaxPooling1D(2),
            LSTM(50, return_sequences=True),
            LSTM(50),
            Dense(25, activation='relu'),
            Dense(10, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def _create_decision_optimization_model(self):
        """創建決策優化模型"""
        model = Sequential([
            Dense(256, activation='relu', input_shape=(100,)),
            Dropout(0.4),
            Dense(128, activation='relu'),
            Dropout(0.3),
            Dense(64, activation='relu'),
            Dense(32, activation='relu'),
            Dense(1, activation='sigmoid')
        ])
        
        model.compile(
            optimizer='adam',
            loss='binary_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def _load_attack_patterns(self):
        """載入攻擊模式"""
        self.attack_patterns = {
            'web_application': {
                'common_vulnerabilities': ['SQL注入', 'XSS', 'CSRF', '文件上傳'],
                'attack_techniques': ['目錄遍歷', '參數污染', '會話劫持'],
                'success_factors': ['輸入驗證不足', '認證機制薄弱', '會話管理不當']
            },
            'network_infrastructure': {
                'common_vulnerabilities': ['弱密碼', '未修補漏洞', '配置錯誤'],
                'attack_techniques': ['端口掃描', '服務枚舉', '暴力破解'],
                'success_factors': ['網路分段不足', '監控覆蓋不全', '補丁管理不當']
            },
            'cloud_environment': {
                'common_vulnerabilities': ['配置錯誤', '權限過大', 'API濫用'],
                'attack_techniques': ['權限提升', '橫向移動', '數據外洩'],
                'success_factors': ['IAM配置不當', '網路隔離不足', '日誌監控不全']
            },
            'mobile_application': {
                'common_vulnerabilities': ['不安全的數據存儲', '弱加密', '代碼混淆不足'],
                'attack_techniques': ['逆向工程', '動態分析', 'API濫用'],
                'success_factors': ['代碼保護不足', 'API安全不當', '證書驗證缺失']
            }
        }
    
    def analyze_attack_context(self, context: AttackContext) -> Dict:
        """分析攻擊上下文"""
        try:
            self.console.print("🔍 分析攻擊上下文...", style="blue")
            
            analysis = {
                'context_id': context.target_id,
                'target_analysis': self._analyze_target(context),
                'environment_analysis': self._analyze_environment(context),
                'threat_landscape': self._analyze_threat_landscape(context),
                'attack_surface': self._analyze_attack_surface(context),
                'risk_factors': self._identify_risk_factors(context),
                'opportunities': self._identify_opportunities(context)
            }
            
            # 使用AI模型進行深度分析
            if ML_AVAILABLE:
                analysis['ml_insights'] = self._get_ml_insights(context)
            
            if DL_AVAILABLE:
                analysis['dl_insights'] = self._get_dl_insights(context)
            
            return analysis
            
        except Exception as e:
            self.console.print(f"❌ 攻擊上下文分析失敗: {e}", style="red")
            return {}
    
    def _analyze_target(self, context: AttackContext) -> Dict:
        """分析目標"""
        target_analysis = {
            'type': context.target_type,
            'complexity': self._assess_target_complexity(context),
            'vulnerability_density': self._calculate_vulnerability_density(context),
            'attack_vectors': self._identify_attack_vectors(context),
            'defense_strength': self._assess_defense_strength(context)
        }
        
        return target_analysis
    
    def _analyze_environment(self, context: AttackContext) -> Dict:
        """分析環境"""
        environment_analysis = {
            'network_type': context.network_environment,
            'security_controls': context.security_controls,
            'monitoring_capabilities': self._assess_monitoring_capabilities(context),
            'isolation_level': self._assess_isolation_level(context),
            'compliance_requirements': self._identify_compliance_requirements(context)
        }
        
        return environment_analysis
    
    def _analyze_threat_landscape(self, context: AttackContext) -> Dict:
        """分析威脅環境"""
        threat_landscape = {
            'known_threats': self._get_known_threats(context),
            'attack_trends': self._get_attack_trends(context),
            'vulnerability_intelligence': self._get_vulnerability_intelligence(context),
            'threat_actors': self._identify_threat_actors(context)
        }
        
        return threat_landscape
    
    def _analyze_attack_surface(self, context: AttackContext) -> Dict:
        """分析攻擊面"""
        attack_surface = {
            'external_surface': self._analyze_external_surface(context),
            'internal_surface': self._analyze_internal_surface(context),
            'cloud_surface': self._analyze_cloud_surface(context),
            'mobile_surface': self._analyze_mobile_surface(context),
            'total_surface_area': self._calculate_total_surface_area(context)
        }
        
        return attack_surface
    
    def _identify_risk_factors(self, context: AttackContext) -> List[Dict]:
        """識別風險因素"""
        risk_factors = []
        
        # 技術風險
        if len(context.security_controls) < 3:
            risk_factors.append({
                'type': '技術風險',
                'description': '安全控制措施不足',
                'severity': 'High',
                'probability': 0.8
            })
        
        # 時間風險
        if context.time_constraints < 24:
            risk_factors.append({
                'type': '時間風險',
                'description': '時間限制過緊',
                'severity': 'Medium',
                'probability': 0.6
            })
        
        # 隱蔽性風險
        if context.stealth_requirements == 'High':
            risk_factors.append({
                'type': '隱蔽性風險',
                'description': '高隱蔽性要求',
                'severity': 'High',
                'probability': 0.7
            })
        
        return risk_factors
    
    def _identify_opportunities(self, context: AttackContext) -> List[Dict]:
        """識別機會"""
        opportunities = []
        
        # 基於攻擊面識別機會
        if context.attack_surface.get('web_applications', 0) > 0:
            opportunities.append({
                'type': 'Web應用攻擊',
                'description': '發現多個Web應用',
                'success_probability': 0.75,
                'effort_required': 'Medium'
            })
        
        # 基於網路環境識別機會
        if context.network_environment == 'Internal':
            opportunities.append({
                'type': '內部網路攻擊',
                'description': '內部網路環境，攻擊難度較低',
                'success_probability': 0.85,
                'effort_required': 'Low'
            })
        
        return opportunities
    
    def _get_ml_insights(self, context: AttackContext) -> Dict:
        """獲取機器學習洞察"""
        if not ML_AVAILABLE:
            return {}
        
        try:
            # 準備特徵數據
            features = self._prepare_features(context)
            
            # 預測攻擊成功率
            success_probability = self._predict_attack_success(features)
            
            # 推薦攻擊技術
            recommended_techniques = self._recommend_techniques(features)
            
            # 評估風險
            risk_score = self._assess_risk(features)
            
            return {
                'success_probability': success_probability,
                'recommended_techniques': recommended_techniques,
                'risk_score': risk_score,
                'confidence_level': 0.85
            }
            
        except Exception as e:
            self.console.print(f"❌ 機器學習洞察獲取失敗: {e}", style="red")
            return {}
    
    def _get_dl_insights(self, context: AttackContext) -> Dict:
        """獲取深度學習洞察"""
        if not DL_AVAILABLE:
            return {}
        
        try:
            # 行為分析
            behavior_analysis = self._analyze_behavior_patterns(context)
            
            # 模式識別
            attack_patterns = self._recognize_attack_patterns(context)
            
            # 決策優化
            optimal_decisions = self._optimize_decisions(context)
            
            return {
                'behavior_analysis': behavior_analysis,
                'attack_patterns': attack_patterns,
                'optimal_decisions': optimal_decisions,
                'confidence_level': 0.90
            }
            
        except Exception as e:
            self.console.print(f"❌ 深度學習洞察獲取失敗: {e}", style="red")
            return {}
    
    def generate_attack_plan(self, context: AttackContext, analysis: Dict) -> AttackPlan:
        """生成攻擊計劃"""
        try:
            self.console.print("🎯 生成攻擊計劃...", style="blue")
            
            # 創建攻擊階段
            attack_phases = self._create_attack_phases(context, analysis)
            
            # 創建決策鏈
            decision_chain = self._create_decision_chain(context, analysis)
            
            # 計算成功概率
            success_probability = self._calculate_success_probability(context, analysis)
            
            # 評估風險等級
            risk_level = self._assess_risk_level(context, analysis)
            
            # 估算持續時間
            estimated_duration = self._estimate_duration(context, analysis)
            
            # 計算資源需求
            resource_requirements = self._calculate_resource_requirements(context, analysis)
            
            plan = AttackPlan(
                plan_id=f"plan_{int(time.time())}",
                target_context=context,
                attack_phases=attack_phases,
                decision_chain=decision_chain,
                success_probability=success_probability,
                risk_level=risk_level,
                estimated_duration=estimated_duration,
                resource_requirements=resource_requirements
            )
            
            return plan
            
        except Exception as e:
            self.console.print(f"❌ 攻擊計劃生成失敗: {e}", style="red")
            return None
    
    def _create_attack_phases(self, context: AttackContext, analysis: Dict) -> List[Dict]:
        """創建攻擊階段"""
        phases = []
        
        # 階段1: 情報收集
        phases.append({
            'phase_id': 'reconnaissance',
            'name': '情報收集',
            'duration': 4,
            'objectives': [
                '收集目標基本信息',
                '識別攻擊面',
                '分析安全控制措施'
            ],
            'techniques': ['OSINT', '網路掃描', '服務枚舉'],
            'success_criteria': ['完成目標分析', '識別至少3個攻擊向量']
        })
        
        # 階段2: 初始訪問
        phases.append({
            'phase_id': 'initial_access',
            'name': '初始訪問',
            'duration': 6,
            'objectives': [
                '獲得初始立足點',
                '建立持久化',
                '收集憑證'
            ],
            'techniques': ['漏洞利用', '釣魚攻擊', '憑證攻擊'],
            'success_criteria': ['成功建立訪問', '獲得基本權限']
        })
        
        # 階段3: 權限提升
        phases.append({
            'phase_id': 'privilege_escalation',
            'name': '權限提升',
            'duration': 8,
            'objectives': [
                '提升到管理員權限',
                '轉儲憑證',
                '建立持久化'
            ],
            'techniques': ['本地提權', '憑證轉儲', '服務濫用'],
            'success_criteria': ['獲得管理員權限', '轉儲憑證成功']
        })
        
        # 階段4: 橫向移動
        phases.append({
            'phase_id': 'lateral_movement',
            'name': '橫向移動',
            'duration': 12,
            'objectives': [
                '橫向移動到其他系統',
                '域環境滲透',
                '收集敏感數據'
            ],
            'techniques': ['Pass-the-Hash', 'RDP', 'SMB'],
            'success_criteria': ['橫向移動成功', '域管理員權限']
        })
        
        # 階段5: 數據外洩
        phases.append({
            'phase_id': 'data_exfiltration',
            'name': '數據外洩',
            'duration': 6,
            'objectives': [
                '識別敏感數據',
                '建立外洩通道',
                '執行數據外洩'
            ],
            'techniques': ['DNS隧道', 'HTTP隧道', '加密傳輸'],
            'success_criteria': ['成功外洩數據', '保持隱蔽性']
        })
        
        return phases
    
    def _create_decision_chain(self, context: AttackContext, analysis: Dict) -> List[DecisionNode]:
        """創建決策鏈"""
        decision_chain = []
        
        # 決策1: 攻擊策略選擇
        decision_chain.append(DecisionNode(
            node_id='strategy_selection',
            decision_type='strategy',
            input_data={'context': context, 'analysis': analysis},
            decision_logic='基於目標類型和環境選擇最優攻擊策略',
            confidence_score=0.85,
            expected_outcome={'strategy': '混合攻擊', 'success_rate': 0.80},
            risk_assessment={'detection_risk': 0.3, 'failure_risk': 0.2}
        ))
        
        # 決策2: 技術選擇
        decision_chain.append(DecisionNode(
            node_id='technique_selection',
            decision_type='technique',
            input_data={'available_techniques': analysis.get('opportunities', [])},
            decision_logic='根據成功概率和風險選擇攻擊技術',
            confidence_score=0.90,
            expected_outcome={'techniques': ['Web攻擊', '憑證攻擊'], 'success_rate': 0.85},
            risk_assessment={'detection_risk': 0.25, 'failure_risk': 0.15}
        ))
        
        # 決策3: 時間分配
        decision_chain.append(DecisionNode(
            node_id='time_allocation',
            decision_type='resource',
            input_data={'time_constraints': context.time_constraints},
            decision_logic='根據時間限制優化攻擊階段時間分配',
            confidence_score=0.80,
            expected_outcome={'allocation': '均衡分配', 'efficiency': 0.90},
            risk_assessment={'time_risk': 0.2, 'quality_risk': 0.1}
        ))
        
        return decision_chain
    
    def _calculate_success_probability(self, context: AttackContext, analysis: Dict) -> float:
        """計算成功概率"""
        base_probability = 0.5
        
        # 基於目標複雜度調整
        target_complexity = analysis.get('target_analysis', {}).get('complexity', 'Medium')
        if target_complexity == 'Low':
            base_probability += 0.2
        elif target_complexity == 'High':
            base_probability -= 0.2
        
        # 基於安全控制調整
        security_controls = len(context.security_controls)
        if security_controls < 3:
            base_probability += 0.15
        elif security_controls > 5:
            base_probability -= 0.15
        
        # 基於時間限制調整
        if context.time_constraints < 24:
            base_probability -= 0.1
        elif context.time_constraints > 72:
            base_probability += 0.1
        
        # 基於AI洞察調整
        ml_insights = analysis.get('ml_insights', {})
        if ml_insights:
            base_probability = ml_insights.get('success_probability', base_probability)
        
        return max(0.0, min(1.0, base_probability))
    
    def _assess_risk_level(self, context: AttackContext, analysis: Dict) -> str:
        """評估風險等級"""
        risk_factors = analysis.get('risk_factors', [])
        high_risk_count = sum(1 for factor in risk_factors if factor.get('severity') == 'High')
        
        if high_risk_count >= 2:
            return 'High'
        elif high_risk_count == 1:
            return 'Medium'
        else:
            return 'Low'
    
    def _estimate_duration(self, context: AttackContext, analysis: Dict) -> int:
        """估算持續時間"""
        base_duration = 24
        
        # 基於目標複雜度調整
        target_complexity = analysis.get('target_analysis', {}).get('complexity', 'Medium')
        if target_complexity == 'High':
            base_duration += 12
        elif target_complexity == 'Low':
            base_duration -= 6
        
        # 基於隱蔽性要求調整
        if context.stealth_requirements == 'High':
            base_duration += 8
        
        return min(base_duration, context.time_constraints)
    
    def _calculate_resource_requirements(self, context: AttackContext, analysis: Dict) -> Dict:
        """計算資源需求"""
        return {
            'computing_power': 'Medium',
            'network_bandwidth': 'Low',
            'storage_space': 'Low',
            'human_resources': 1,
            'specialized_tools': ['Nmap', 'Metasploit', 'Custom Scripts'],
            'estimated_cost': 1000
        }
    
    def execute_attack_plan(self, plan: AttackPlan) -> Dict:
        """執行攻擊計劃"""
        try:
            self.console.print("🚀 執行攻擊計劃...", style="blue")
            
            execution_results = {
                'plan_id': plan.plan_id,
                'start_time': datetime.now().isoformat(),
                'phase_results': [],
                'overall_success': True,
                'total_duration': 0,
                'lessons_learned': []
            }
            
            # 執行每個攻擊階段
            for phase in plan.attack_phases:
                phase_result = self._execute_attack_phase(phase, plan)
                execution_results['phase_results'].append(phase_result)
                
                if not phase_result['success']:
                    execution_results['overall_success'] = False
                    break
            
            execution_results['end_time'] = datetime.now().isoformat()
            execution_results['total_duration'] = self._calculate_total_duration(execution_results['phase_results'])
            
            # 學習和適應
            self._learn_from_execution(execution_results)
            
            return execution_results
            
        except Exception as e:
            self.console.print(f"❌ 攻擊計劃執行失敗: {e}", style="red")
            return {}
    
    def _execute_attack_phase(self, phase: Dict, plan: AttackPlan) -> Dict:
        """執行攻擊階段"""
        try:
            self.console.print(f"⚡ 執行階段: {phase['name']}", style="yellow")
            
            phase_result = {
                'phase_id': phase['phase_id'],
                'name': phase['name'],
                'start_time': datetime.now().isoformat(),
                'success': False,
                'techniques_used': [],
                'results': {},
                'duration': 0
            }
            
            # 模擬階段執行
            for technique in phase['techniques']:
                technique_result = self._execute_technique(technique, phase)
                phase_result['techniques_used'].append(technique_result)
                
                if technique_result['success']:
                    phase_result['success'] = True
            
            phase_result['end_time'] = datetime.now().isoformat()
            phase_result['duration'] = self._calculate_phase_duration(phase_result)
            
            return phase_result
            
        except Exception as e:
            self.console.print(f"❌ 攻擊階段執行失敗: {e}", style="red")
            return {'phase_id': phase['phase_id'], 'success': False}
    
    def _execute_technique(self, technique: str, phase: Dict) -> Dict:
        """執行攻擊技術"""
        try:
            # 模擬技術執行
            success = random.random() > 0.3  # 70% 成功率
            
            return {
                'technique': technique,
                'success': success,
                'execution_time': random.uniform(1, 5),
                'results': f"{technique}執行{'成功' if success else '失敗'}"
            }
            
        except Exception as e:
            return {'technique': technique, 'success': False, 'error': str(e)}
    
    def _learn_from_execution(self, results: Dict):
        """從執行中學習"""
        try:
            # 記錄學習數據
            learning_data = {
                'timestamp': datetime.now().isoformat(),
                'plan_id': results['plan_id'],
                'success': results['overall_success'],
                'duration': results['total_duration'],
                'phases': len(results['phase_results'])
            }
            
            self.learning_data.append(learning_data)
            
            # 更新模型
            if len(self.learning_data) > 10:
                self._update_models()
            
        except Exception as e:
            self.console.print(f"❌ 學習過程失敗: {e}", style="red")
    
    def _update_models(self):
        """更新模型"""
        try:
            if ML_AVAILABLE and self.learning_data:
                # 準備訓練數據
                X, y = self._prepare_training_data()
                
                # 重新訓練模型
                for model_name, model in self.ml_models.items():
                    if hasattr(model, 'fit'):
                        model.fit(X, y)
            
            self.console.print("✅ 模型更新完成", style="green")
            
        except Exception as e:
            self.console.print(f"❌ 模型更新失敗: {e}", style="red")
    
    def _prepare_training_data(self) -> Tuple[np.ndarray, np.ndarray]:
        """準備訓練數據"""
        # 簡化的特徵提取
        features = []
        labels = []
        
        for data in self.learning_data:
            feature = [
                data.get('duration', 0),
                data.get('phases', 0),
                1 if data.get('success') else 0
            ]
            features.append(feature)
            labels.append(1 if data.get('success') else 0)
        
        return np.array(features), np.array(labels)
    
    def run_ai_enhanced_decision_engine(self, target_info: Dict) -> Dict:
        """運行AI增強決策引擎"""
        try:
            self.console.print("🚀 啟動AI增強決策引擎", style="bold blue")
            
            # 創建攻擊上下文
            context = AttackContext(
                target_id=target_info.get('id', 'target_001'),
                target_type=target_info.get('type', 'web_application'),
                network_environment=target_info.get('network', 'Internal'),
                security_controls=target_info.get('security_controls', []),
                attack_surface=target_info.get('attack_surface', {}),
                time_constraints=target_info.get('time_constraints', 48),
                stealth_requirements=target_info.get('stealth', 'Medium'),
                success_criteria=target_info.get('criteria', []),
                historical_data=target_info.get('historical', {})
            )
            
            # 分析攻擊上下文
            analysis = self.analyze_attack_context(context)
            if not analysis:
                return {}
            
            # 生成攻擊計劃
            plan = self.generate_attack_plan(context, analysis)
            if not plan:
                return {}
            
            # 執行攻擊計劃
            results = self.execute_attack_plan(plan)
            
            # 顯示結果
            self._display_results(plan, results)
            
            return {
                'plan': plan,
                'results': results,
                'analysis': analysis
            }
            
        except Exception as e:
            self.console.print(f"❌ AI增強決策引擎運行失敗: {e}", style="red")
            return {}
    
    def _display_results(self, plan: AttackPlan, results: Dict):
        """顯示結果"""
        # 創建計劃表格
        plan_table = Table(title="🎯 攻擊計劃")
        plan_table.add_column("階段", style="cyan")
        plan_table.add_column("持續時間", style="green")
        plan_table.add_column("技術", style="yellow")
        plan_table.add_column("成功概率", style="red")
        
        for phase in plan.attack_phases:
            plan_table.add_row(
                phase['name'],
                f"{phase['duration']}小時",
                ', '.join(phase['techniques']),
                f"{plan.success_probability:.1%}"
            )
        
        self.console.print(plan_table)
        
        # 顯示執行結果
        result_panel = Panel(
            f"計劃ID: {plan.plan_id}\n"
            f"總體成功: {'✅' if results.get('overall_success') else '❌'}\n"
            f"總持續時間: {results.get('total_duration', 0)}小時\n"
            f"風險等級: {plan.risk_level}",
            title="📊 執行結果",
            border_style="green" if results.get('overall_success') else "red"
        )
        self.console.print(result_panel)

def main():
    """主函數"""
    engine = AIEnhancedDecisionEngine()
    
    # 示例目標信息
    target_info = {
        'id': 'target_001',
        'type': 'web_application',
        'network': 'Internal',
        'security_controls': ['Firewall', 'WAF', 'IDS'],
        'attack_surface': {
            'web_applications': 3,
            'databases': 1,
            'servers': 5
        },
        'time_constraints': 48,
        'stealth': 'High',
        'criteria': ['獲得管理員權限', '提取敏感數據'],
        'historical': {}
    }
    
    # 運行AI增強決策引擎
    results = engine.run_ai_enhanced_decision_engine(target_info)
    
    if results:
        console.print("✅ AI增強決策引擎運行完成", style="green")
    else:
        console.print("❌ AI增強決策引擎運行失敗", style="red")

if __name__ == "__main__":
    main()
