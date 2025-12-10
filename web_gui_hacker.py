from flask import Flask, render_template_string, request, jsonify
import re
from typing import Tuple
import threading
import webbrowser
import time

app = Flask(__name__)

class InspirationHackerWeb:
    def __init__(self):
        pass
    
    def assess_clarity(self, text: str) -> float:
        """评估输入的清晰度"""
        text = text.lower().strip()
        
        # 关键词评分
        clarity_keywords = [
            ("logo", 0.8), ("icon", 0.8), ("avatar", 0.8), ("character", 0.8),
            ("poster", 0.7), ("banner", 0.7), ("art", 0.7), ("image", 0.7),
            ("story", 0.7), ("script", 0.7), ("outline", 0.7), ("narrative", 0.7),
            ("code", 0.8), ("function", 0.8), ("algorithm", 0.8), ("program", 0.8),
            ("chatgpt", 0.9), ("midjourney", 0.9), ("python", 0.9), ("javascript", 0.9),
            ("cyberpunk", 0.8), ("fantasy", 0.7), ("sci-fi", 0.7), ("minimalist", 0.7),
            ("realistic", 0.7), ("cartoon", 0.7), ("anime", 0.7), ("oil painting", 0.8)
        ]
        
        score = 0.3  # 基础分数
        
        for keyword, weight in clarity_keywords:
            if keyword in text:
                score += weight * 0.3
        
        # 长度评分（太短可能不够具体）
        if len(text) > 20:
            score += 0.2
        if len(text) > 50:
            score += 0.1
        
        # 限制在0-1之间
        return min(1.0, score)
    
    def detect_content_type(self, text: str) -> str:
        """检测内容类型"""
        text_lower = text.lower()
        
        image_indicators = ["image", "logo", "icon", "avatar", "art", "picture", "design", "visual", "poster", "banner"]
        text_indicators = ["story", "narrative", "script", "outline", "article", "content", "text", "copy", "writing"]
        code_indicators = ["code", "function", "program", "script", "algorithm", "python", "javascript", "app"]
        
        if any(indicator in text_lower for indicator in image_indicators):
            return "image"
        elif any(indicator in text_lower for indicator in text_indicators):
            return "text"
        elif any(indicator in text_lower for indicator in code_indicators):
            return "code"
        else:
            return "general"
    
    def generate_options(self, user_input: str) -> str:
        """为模糊输入生成选项"""
        # 检测用户可能想要的内容类型
        content_type = self.detect_content_type(user_input)
        
        if content_type == "image":
            options = [
                "A. 详细插画风格 - 适合社交媒体头像/海报",
                "B. 极简线条风格 - 适合Logo/图标",
                "C. 写实风格 - 适合产品展示图",
                "D. 卡通风格 - 适合儿童内容"
            ]
        elif content_type == "text":
            options = [
                "A. 故事大纲 - 适合小说/剧本创作",
                "B. 营销文案 - 适合广告/推广",
                "C. 学术分析 - 适合研究/报告",
                "D. 对话脚本 - 适合聊天机器人"
            ]
        elif content_type == "code":
            options = [
                "A. Python脚本 - 适合数据处理/自动化",
                "B. JavaScript - 适合网页/交互应用",
                "C. Python类 - 适合面向对象设计",
                "D. 函数库 - 适合可重用代码"
            ]
        else:
            # 通用选项
            options = [
                "A. 图像生成 - 适合Midjourney/Leonardo",
                "B. 文案创作 - 适合ChatGPT/GPT-4",
                "C. 代码编写 - 适合Python/JavaScript",
                "D. 策划方案 - 适合项目规划"
            ]
        
        result = f"# ⚡️ 灵感黑客 - MVP起步指令\n"
        result += f"> **目标工具**：[待定]\n"
        result += f"> **预判需求**：{user_input}\n\n"
        result += "## 选项列表\n"
        result += f"检测到您的需求是：{user_input}，以下是可能的实现方向：\n\n"
        
        for option in options:
            result += f"- {option}\n"
        
        result += "\n## 操作建议\n"
        result += "请明确选择一个方向，然后我会为您提供具体的Prompt。"
        
        return result
    
    def generate_image_prompt(self, user_input: str) -> str:
        """生成图像类Prompt"""
        # 检测风格关键词
        style_keywords = {
            "cyberpunk": "cyberpunk, neon lights, futuristic, dark, electric blue and magenta",
            "fantasy": "fantasy, magical, enchanted, mythical creatures, mystical",
            "realistic": "realistic, photorealistic, detailed, lifelike, high resolution",
            "cartoon": "cartoon style, colorful, simplified shapes, animated",
            "anime": "anime style, large eyes, vibrant colors, detailed",
            "minimalist": "minimalist, simple, clean lines, monochrome, geometric",
            "oil painting": "oil painting, brush strokes, classical art, textured"
        }
        
        user_lower = user_input.lower()
        detected_style = "detailed, high quality, 8k resolution"
        
        for style, description in style_keywords.items():
            if style in user_lower:
                detected_style = description
                break
        
        result = f"# ⚡️ {user_input.title()} - MVP起步指令\n"
        result += f"> **目标工具**：Midjourney v6 / Leonardo\n"
        result += f"> **预判需求**：{user_input}\n\n"
        result += "## 1. Role (赋予灵魂)\n"
        result += "你现在是顶级概念艺术家。\n\n"
        result += "## 2. The Command (一键执行)\n"
        result += f"{user_input}, {detected_style}, professional lighting, masterpiece, best quality\n\n"
        result += "## 3. Quick Fix (快速微调)\n"
        result += "如果出来的效果太普通，请对它说：\"增加更多细节和光影效果\""
        
        return result
    
    def generate_text_prompt(self, user_input: str) -> str:
        """生成文本类Prompt"""
        result = f"# ⚡️ {user_input.title()} - MVP起步指令\n"
        result += f"> **目标工具**：ChatGPT-4 / Claude\n"
        result += f"> **预判需求**：{user_input}\n\n"
        result += "## 1. Role (赋予灵魂)\n"
        result += "你现在是顶级文案策划师。\n\n"
        result += "## 2. The Command (一键执行)\n"
        result += f"请为我创作: {user_input}\n"
        result += "要求：\n"
        result += "- 内容要有创意和吸引力\n"
        result += "- 语言生动有趣\n"
        result += "- 结构清晰，逻辑完整\n"
        result += "- 符合目标受众需求\n\n"
        result += "## 3. Quick Fix (快速微调)\n"
        result += "如果出来的效果太正式，请对它说：\"用更轻松幽默的语气重写\""
        
        return result
    
    def generate_code_prompt(self, user_input: str) -> str:
        """生成代码类Prompt"""
        result = f"# ⚡️ {user_input.title()} - MVP起步指令\n"
        result += f"> **目标工具**：ChatGPT-4 / GitHub Copilot\n"
        result += f"> **预判需求**：{user_input}\n\n"
        result += "## 1. Role (赋予灵魂)\n"
        result += "你现在是顶级Python开发工程师。\n\n"
        result += "## 2. The Command (一键执行)\n"
        result += f"请为我编写: {user_input}\n"
        result += "要求：\n"
        result += "- 代码要有详细注释\n"
        result += "- 遵循PEP8规范\n"
        result += "- 包含错误处理\n"
        result += "- 代码可复用性强\n\n"
        result += "## 3. Quick Fix (快速微调)\n"
        result += "如果出来的效果太复杂，请对它说：\"提供更简洁的实现方案\""
        
        return result
    
    def generate_general_prompt(self, user_input: str) -> str:
        """生成通用Prompt"""
        result = f"# ⚡️ {user_input.title()} - MVP起步指令\n"
        result += f"> **目标工具**：ChatGPT-4 / Claude\n"
        result += f"> **预判需求**：{user_input}\n\n"
        result += "## 1. Role (赋予灵魂)\n"
        result += "你现在是顶级创意策划师。\n\n"
        result += "## 2. The Command (一键执行)\n"
        result += f"请为我实现: {user_input}\n"
        result += "要求：\n"
        result += "- 提供详细的执行方案\n"
        result += "- 考虑实际可操作性\n"
        result += "- 包含关键步骤和注意事项\n\n"
        result += "## 3. Quick Fix (快速微调)\n"
        result += "如果出来的效果太笼统，请对它说：\"提供更具体的实施细节\""
        
        return result
    
    def generate_direct_prompt(self, user_input: str) -> str:
        """为清晰输入直接生成Prompt"""
        content_type = self.detect_content_type(user_input)
        
        if content_type == "image":
            return self.generate_image_prompt(user_input)
        elif content_type == "text":
            return self.generate_text_prompt(user_input)
        elif content_type == "code":
            return self.generate_code_prompt(user_input)
        else:
            return self.generate_general_prompt(user_input)

hacker = InspirationHackerWeb()

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>灵感黑客 (Inspiration Hacker) - 光速生成AI提示词</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Open Sans', 'Helvetica Neue', sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f7fa;
        }
        .container {
            background: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        h1 {
            color: #2c3e50;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.2em;
        }
        .input-section {
            margin-bottom: 30px;
        }
        textarea {
            width: 100%;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
            resize: vertical;
            min-height: 120px;
            box-sizing: border-box;
        }
        textarea:focus {
            outline: none;
            border-color: #3498db;
            box-shadow: 0 0 0 3px rgba(52, 152, 219, 0.2);
        }
        .button-container {
            text-align: center;
            margin: 20px 0;
        }
        button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 15px 30px;
            font-size: 18px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: bold;
        }
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);
        }
        button:disabled {
            background: #bdc3c7;
            cursor: not-allowed;
            transform: none;
            box-shadow: none;
        }
        .result-section {
            margin-top: 30px;
        }
        .result-box {
            background: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 8px;
            padding: 20px;
            white-space: pre-wrap;
            font-family: 'Courier New', monospace;
            font-size: 14px;
            line-height: 1.5;
            max-height: 500px;
            overflow-y: auto;
        }
        .status {
            text-align: center;
            padding: 10px;
            margin: 10px 0;
            border-radius: 5px;
        }
        .loading {
            background: #fff3cd;
            color: #856404;
        }
        .success {
            background: #d4edda;
            color: #155724;
        }
        .error {
            background: #f8d7da;
            color: #721c24;
        }
        .copy-btn {
            margin-top: 10px;
            background: #28a745;
        }
        .copy-btn:hover {
            background: #218838;
        }
        .clear-btn {
            background: #6c757d;
            margin-left: 10px;
        }
        .clear-btn:hover {
            background: #5a6268;
        }
        .button-group {
            text-align: center;
            margin-top: 10px;
        }
        @media (max-width: 768px) {
            .container {
                padding: 15px;
            }
            h1 {
                font-size: 1.8em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>⚡️ 灵感黑客 (Inspiration Hacker)</h1>
        <h2>光速生成AI提示词</h2>
        
        <div class="input-section">
            <label for="userInput"><strong>输入你的创意想法:</strong></label>
            <textarea id="userInput" placeholder="例如：赛博朋克风格的头像、一个简单的待办事项应用、写一篇关于气候变化的文章..."></textarea>
        </div>
        
        <div class="button-container">
            <button onclick="generatePrompt()" id="generateBtn">⚡️ 光速生成提示词</button>
        </div>
        
        <div id="status" class="status" style="display: none;"></div>
        
        <div class="result-section">
            <label for="resultBox"><strong>生成的提示词:</strong></label>
            <div id="resultBox" class="result-box"></div>
            
            <div class="button-group">
                <button class="copy-btn" onclick="copyResult()">📋 复制结果</button>
                <button class="clear-btn" onclick="clearAll()">🗑️ 清空</button>
            </div>
        </div>
    </div>

    <script>
        async function generatePrompt() {
            const userInput = document.getElementById('userInput').value.trim();
            const generateBtn = document.getElementById('generateBtn');
            const status = document.getElementById('status');
            const resultBox = document.getElementById('resultBox');
            
            if (!userInput) {
                alert('请输入您的创意想法');
                return;
            }
            
            // 显示加载状态
            generateBtn.disabled = true;
            generateBtn.textContent = '正在生成...';
            status.className = 'status loading';
            status.textContent = '正在生成提示词...';
            status.style.display = 'block';
            
            try {
                const response = await fetch('/generate', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({input: userInput})
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    resultBox.textContent = data.result;
                    status.className = 'status success';
                    status.textContent = '生成完成！';
                } else {
                    status.className = 'status error';
                    status.textContent = '生成失败: ' + data.error;
                }
            } catch (error) {
                status.className = 'status error';
                status.textContent = '网络错误: ' + error.message;
            } finally {
                generateBtn.disabled = false;
                generateBtn.textContent = '⚡️ 光速生成提示词';
                setTimeout(() => {
                    status.style.display = 'none';
                }, 3000);
            }
        }
        
        function copyResult() {
            const resultBox = document.getElementById('resultBox');
            if (resultBox.textContent) {
                navigator.clipboard.writeText(resultBox.textContent).then(() => {
                    alert('已复制到剪贴板！');
                }).catch(err => {
                    console.error('复制失败: ', err);
                    // 降级方案
                    const textArea = document.createElement('textarea');
                    textArea.value = resultBox.textContent;
                    document.body.appendChild(textArea);
                    textArea.select();
                    document.execCommand('copy');
                    document.body.removeChild(textArea);
                    alert('已复制到剪贴板！');
                });
            } else {
                alert('没有可复制的内容');
            }
        }
        
        function clearAll() {
            document.getElementById('userInput').value = '';
            document.getElementById('resultBox').textContent = '';
            document.getElementById('status').style.display = 'none';
        }
        
        // 支持回车键生成（Shift+Enter换行）
        document.getElementById('userInput').addEventListener('keydown', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                generatePrompt();
            }
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.get_json()
        user_input = data.get('input', '').strip()
        
        if not user_input:
            return jsonify({'error': '输入不能为空'}), 400
        
        # 分析输入清晰度并生成结果
        clarity_score = hacker.assess_clarity(user_input)
        
        if clarity_score < 0.6:
            # 意图模糊，提供选项
            result = hacker.generate_options(user_input)
        else:
            # 意图清晰，直接生成prompt
            result = hacker.generate_direct_prompt(user_input)
        
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def open_browser():
    """在新线程中打开浏览器"""
    time.sleep(2)  # 等待服务器启动
    webbrowser.open('http://localhost:5000')

if __name__ == '__main__':
    # 在新线程中启动浏览器
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    print("灵感黑客Web界面已启动！")
    print("请访问 http://localhost:5000")
    print("如果浏览器没有自动打开，请手动访问上述地址")
    
    app.run(host='0.0.0.0', port=5000, debug=False)