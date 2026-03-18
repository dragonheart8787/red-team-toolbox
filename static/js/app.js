// 滲透測試工具套件 Web UI JavaScript
class PenetrationTestingUI {
    constructor() {
        this.currentTasks = new Map();
        this.taskResults = new Map();
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadDashboardData();
        this.startRealTimeUpdates();
    }

    setupEventListeners() {
        // 工具卡片點擊事件
        document.addEventListener('click', (e) => {
            if (e.target.closest('.tool-card')) {
                const toolCard = e.target.closest('.tool-card');
                const toolId = toolCard.dataset.toolId;
                this.showToolModal(toolId);
            }
        });

        // 快速掃描按鈕
        const quickScanBtn = document.getElementById('quickScanBtn');
        if (quickScanBtn) {
            quickScanBtn.addEventListener('click', () => {
                this.runQuickScan();
            });
        }

        // 工具過濾器
        const filterButtons = document.querySelectorAll('.filter-btn');
        filterButtons.forEach(btn => {
            btn.addEventListener('click', () => {
                this.filterTools(btn.dataset.category);
            });
        });

        // 搜索功能
        const searchInput = document.getElementById('toolSearch');
        if (searchInput) {
            searchInput.addEventListener('input', (e) => {
                this.searchTools(e.target.value);
            });
        }

        // 模態框關閉事件
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('modal') || e.target.classList.contains('close')) {
                this.closeModal(e.target.closest('.modal'));
            }
        });

        // 鍵盤快捷鍵
        document.addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.key === 'k') {
                e.preventDefault();
                document.getElementById('toolSearch').focus();
            }
        });
    }

    async loadDashboardData() {
        try {
            const response = await fetch('/api/dashboard');
            const data = await response.json();
            this.updateDashboardStats(data);
        } catch (error) {
            console.error('載入儀表板數據失敗:', error);
        }
    }

    updateDashboardStats(data) {
        const statsElements = {
            'totalTasks': document.getElementById('totalTasks'),
            'runningTasks': document.getElementById('runningTasks'),
            'completedTasks': document.getElementById('completedTasks'),
            'errorTasks': document.getElementById('errorTasks')
        };

        Object.keys(statsElements).forEach(key => {
            if (statsElements[key] && data[key] !== undefined) {
                statsElements[key].textContent = data[key];
            }
        });
    }

    async showToolModal(toolId) {
        try {
            const response = await fetch(`/api/tools/${toolId}`);
            const tool = await response.json();
            
            const modal = document.getElementById('toolModal');
            const modalTitle = modal.querySelector('.modal-title');
            const modalBody = modal.querySelector('.modal-body');
            const targetInput = modal.querySelector('#targetInput');

            modalTitle.innerHTML = `${tool.icon} ${tool.name}`;
            modalBody.innerHTML = `
                <p class="text-muted mb-3">${tool.description}</p>
                <div class="mb-3">
                    <label for="targetInput" class="form-label">目標地址</label>
                    <input type="text" class="form-control" id="targetInput" 
                           placeholder="例如: example.com 或 192.168.1.1">
                </div>
                <div class="mb-3">
                    <label class="form-label">掃描選項</label>
                    <div class="form-check">
                        <input class="form-check-input" type="checkbox" id="aggressiveScan" checked>
                        <label class="form-check-label" for="aggressiveScan">
                            激進掃描模式
                        </label>
                    </div>
                    <div class="form-check">
                        <input class="form-check-input" type="checkbox" id="stealthMode">
                        <label class="form-check-label" for="stealthMode">
                            隱身模式
                        </label>
                    </div>
                </div>
            `;

            // 重新綁定運行按鈕事件
            const runBtn = modal.querySelector('.btn-primary');
            runBtn.onclick = () => this.runTool(toolId, targetInput.value);
            
            // 顯示模態框
            const bootstrapModal = new bootstrap.Modal(modal);
            bootstrapModal.show();
        } catch (error) {
            console.error('載入工具詳情失敗:', error);
            this.showToast('載入工具詳情失敗', 'error');
        }
    }

    async runTool(toolId, target) {
        if (!target.trim()) {
            this.showToast('請輸入目標地址', 'warning');
            return;
        }

        try {
            const modal = document.getElementById('toolModal');
            const runBtn = modal.querySelector('.btn-primary');
            const originalText = runBtn.innerHTML;
            
            // 顯示加載狀態
            runBtn.innerHTML = '<span class="loading-spinner"></span> 執行中...';
            runBtn.disabled = true;

            const response = await fetch('/api/run_tool', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    tool_id: toolId,
                    target: target,
                    options: {
                        aggressive: document.getElementById('aggressiveScan').checked,
                        stealth: document.getElementById('stealthMode').checked
                    }
                })
            });

            const result = await response.json();
            
            if (result.success) {
                this.showToast(`工具 ${toolId} 已開始執行`, 'success');
                this.currentTasks.set(result.task_id, {
                    tool_id: toolId,
                    target: target,
                    status: 'running',
                    start_time: new Date()
                });
                this.updateTaskList();
            } else {
                this.showToast(`執行失敗: ${result.error}`, 'error');
            }
        } catch (error) {
            console.error('執行工具失敗:', error);
            this.showToast('執行工具失敗', 'error');
        } finally {
            // 恢復按鈕狀態
            const runBtn = document.querySelector('#toolModal .btn-primary');
            runBtn.innerHTML = '開始執行';
            runBtn.disabled = false;
        }
    }

    async runQuickScan() {
        const target = document.getElementById('globalTarget').value;
        if (!target.trim()) {
            this.showToast('請輸入目標地址', 'warning');
            return;
        }

        try {
            const response = await fetch('/api/quick_scan', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ target: target })
            });

            const result = await response.json();
            
            if (result.success) {
                this.showToast('快速掃描已開始', 'success');
                // 跳轉到結果頁面
                window.location.href = '/results';
            } else {
                this.showToast(`快速掃描失敗: ${result.error}`, 'error');
            }
        } catch (error) {
            console.error('快速掃描失敗:', error);
            this.showToast('快速掃描失敗', 'error');
        }
    }

    filterTools(category) {
        const toolCards = document.querySelectorAll('.tool-card');
        const filterButtons = document.querySelectorAll('.filter-btn');

        // 更新按鈕狀態
        filterButtons.forEach(btn => {
            btn.classList.remove('active');
        });
        event.target.classList.add('active');

        // 過濾工具卡片
        toolCards.forEach(card => {
            if (category === 'all' || card.dataset.category === category) {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        });
    }

    searchTools(query) {
        const toolCards = document.querySelectorAll('.tool-card');
        const searchTerm = query.toLowerCase();

        toolCards.forEach(card => {
            const toolName = card.querySelector('.card-title').textContent.toLowerCase();
            const toolDesc = card.querySelector('.card-text').textContent.toLowerCase();
            
            if (toolName.includes(searchTerm) || toolDesc.includes(searchTerm)) {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        });
    }

    updateTaskList() {
        const taskList = document.getElementById('taskList');
        if (!taskList) return;

        taskList.innerHTML = '';
        
        this.currentTasks.forEach((task, taskId) => {
            const taskElement = document.createElement('div');
            taskElement.className = 'task-item card mb-2';
            taskElement.innerHTML = `
                <div class="card-body p-3">
                    <div class="d-flex justify-content-between align-items-center">
                        <div>
                            <h6 class="mb-1">${task.tool_id}</h6>
                            <small class="text-muted">目標: ${task.target}</small>
                        </div>
                        <div class="text-end">
                            <span class="badge badge-primary">${task.status}</span>
                            <br>
                            <small class="text-muted">${this.formatTime(task.start_time)}</small>
                        </div>
                    </div>
                    <div class="progress mt-2" style="height: 4px;">
                        <div class="progress-bar" style="width: ${task.status === 'completed' ? '100%' : '60%'}"></div>
                    </div>
                </div>
            `;
            taskList.appendChild(taskElement);
        });
    }

    formatTime(date) {
        const now = new Date();
        const diff = now - new Date(date);
        const minutes = Math.floor(diff / 60000);
        return `${minutes} 分鐘前`;
    }

    startRealTimeUpdates() {
        setInterval(() => {
            this.updateTaskStatus();
        }, 5000); // 每5秒更新一次
    }

    async updateTaskStatus() {
        this.currentTasks.forEach(async (task, taskId) => {
            if (task.status === 'running') {
                try {
                    const response = await fetch(`/api/task_status/${taskId}`);
                    const status = await response.json();
                    
                    if (status.status !== 'running') {
                        task.status = status.status;
                        this.taskResults.set(taskId, status.results);
                        this.updateTaskList();
                        
                        if (status.status === 'completed') {
                            this.showToast(`任務 ${taskId} 已完成`, 'success');
                        } else if (status.status === 'error') {
                            this.showToast(`任務 ${taskId} 執行失敗`, 'error');
                        }
                    }
                } catch (error) {
                    console.error('更新任務狀態失敗:', error);
                }
            }
        });
    }

    showToast(message, type = 'info') {
        const toastContainer = document.getElementById('toastContainer');
        if (!toastContainer) return;

        const toast = document.createElement('div');
        toast.className = `toast align-items-center text-white bg-${type} border-0`;
        toast.setAttribute('role', 'alert');
        toast.innerHTML = `
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        `;

        toastContainer.appendChild(toast);
        
        const bsToast = new bootstrap.Toast(toast);
        bsToast.show();

        // 自動移除
        toast.addEventListener('hidden.bs.toast', () => {
            toast.remove();
        });
    }

    closeModal(modal) {
        if (modal) {
            const bootstrapModal = bootstrap.Modal.getInstance(modal);
            if (bootstrapModal) {
                bootstrapModal.hide();
            }
        }
    }

    // 圖表相關方法
    initCharts() {
        this.initSystemResourceChart();
        this.initToolUsageChart();
        this.initVulnerabilityChart();
    }

    initSystemResourceChart() {
        const ctx = document.getElementById('systemResourceChart');
        if (!ctx) return;

        new Chart(ctx, {
            type: 'line',
            data: {
                labels: ['00:00', '04:00', '08:00', '12:00', '16:00', '20:00'],
                datasets: [{
                    label: 'CPU 使用率',
                    data: [45, 52, 38, 65, 72, 58],
                    borderColor: '#6366f1',
                    backgroundColor: 'rgba(99, 102, 241, 0.1)',
                    tension: 0.4
                }, {
                    label: '記憶體使用率',
                    data: [60, 65, 58, 72, 78, 68],
                    borderColor: '#8b5cf6',
                    backgroundColor: 'rgba(139, 92, 246, 0.1)',
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: {
                            color: '#cbd5e1'
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            color: '#334155'
                        },
                        ticks: {
                            color: '#cbd5e1'
                        }
                    },
                    x: {
                        grid: {
                            color: '#334155'
                        },
                        ticks: {
                            color: '#cbd5e1'
                        }
                    }
                }
            }
        });
    }

    initToolUsageChart() {
        const ctx = document.getElementById('toolUsageChart');
        if (!ctx) return;

        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['網路偵察', '網站滲透', '進階掃描', '程式監控'],
                datasets: [{
                    data: [30, 25, 20, 25],
                    backgroundColor: [
                        '#6366f1',
                        '#8b5cf6',
                        '#10b981',
                        '#f59e0b'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            color: '#cbd5e1'
                        }
                    }
                }
            }
        });
    }

    initVulnerabilityChart() {
        const ctx = document.getElementById('vulnerabilityChart');
        if (!ctx) return;

        new Chart(ctx, {
            type: 'bar',
            data: {
                labels: ['SQL 注入', 'XSS', 'CSRF', 'LFI', '命令注入'],
                datasets: [{
                    label: '發現的漏洞',
                    data: [12, 8, 5, 3, 7],
                    backgroundColor: [
                        '#ef4444',
                        '#f59e0b',
                        '#10b981',
                        '#6366f1',
                        '#8b5cf6'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: {
                            color: '#334155'
                        },
                        ticks: {
                            color: '#cbd5e1'
                        }
                    },
                    x: {
                        grid: {
                            color: '#334155'
                        },
                        ticks: {
                            color: '#cbd5e1'
                        }
                    }
                }
            }
        });
    }
}

// 頁面載入完成後初始化
document.addEventListener('DOMContentLoaded', () => {
    window.pentestUI = new PenetrationTestingUI();
    
    // 初始化圖表
    if (typeof Chart !== 'undefined') {
        window.pentestUI.initCharts();
    }
});

// 工具提示初始化
document.addEventListener('DOMContentLoaded', () => {
    const tooltips = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    tooltips.forEach(tooltip => {
        new bootstrap.Tooltip(tooltip);
    });
});

// 全局錯誤處理
window.addEventListener('error', (event) => {
    console.error('JavaScript 錯誤:', event.error);
    if (window.pentestUI) {
        window.pentestUI.showToast('發生錯誤，請檢查控制台', 'error');
    }
});

// 網絡狀態監控
window.addEventListener('online', () => {
    if (window.pentestUI) {
        window.pentestUI.showToast('網絡連接已恢復', 'success');
    }
});

window.addEventListener('offline', () => {
    if (window.pentestUI) {
        window.pentestUI.showToast('網絡連接已斷開', 'warning');
    }
}); 