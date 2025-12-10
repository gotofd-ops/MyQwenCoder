import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import re
from typing import Tuple

class InspirationHackerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("灵感黑客 (Inspiration Hacker) - 光速生成AI提示词")
        self.root.geometry("900x700")
        
        # 设置样式
        style = ttk.Style()
        style.theme_use('clam')
        
        # 主框架
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # 输入区域
        ttk.Label(main_frame, text="输入你的创意想法:").grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))
        
        self.input_text = scrolledtext.ScrolledText(main_frame, height=8, width=80)
        self.input_text.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # 生成按钮
        generate_btn = ttk.Button(main_frame, text="⚡️ 光速生成提示词", command=self.generate_prompt)
        generate_btn.grid(row=2, column=0, columnspan=2, pady=(0, 10))
        
        # 结果显示区域
        ttk.Label(main_frame, text="生成的提示词:").grid(row=3, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))
        
        # 创建带滚动条的文本框来显示结果
        result_frame = ttk.Frame(main_frame)
        result_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        
        self.result_text = scrolledtext.ScrolledText(result_frame, height=20, width=80, wrap=tk.WORD)
        result_scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=result_scrollbar.set)
        
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        result_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # 配置主框架的行权重，使结果显示区域可以扩展
        main_frame.rowconfigure(4, weight=1)
        
        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=(10, 0))
        
        copy_btn = ttk.Button(button_frame, text="复制结果", command=self.copy_result)
        copy_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        clear_btn = ttk.Button(button_frame, text="清空", command=self.clear_all)
        clear_btn.pack(side=tk.LEFT)
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪 - 输入您的创意想法并点击生成")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
    def generate_prompt(self):
        """生成AI提示词"""
        user_input = self.input_text.get("1.0", tk.END).strip()
        
        if not user_input:
            messagebox.showwarning("警告", "请输入您的创意想法")
            return
        
        self.status_var.set("正在生成提示词...")
        self.root.update()
        
        try:
            # 分析输入清晰度并生成结果
            result = self.process_input(user_input)
            self.result_text.delete("1.0", tk.END)
            self.result_text.insert("1.0", result)
            self.status_var.set("生成完成")
        except Exception as e:
            messagebox.showerror("错误", f"生成过程中出现错误: {str(e)}")
            self.status_var.set("生成失败")
    
    def process_input(self, user_input: str) -> str:
        """处理用户输入并生成相应内容"""
        # 简单分析输入清晰度
        clarity_score = self.assess_clarity(user_input)
        
        if clarity_score < 0.6:
            # 意图模糊，提供选项
            return self.generate_options(user_input)
        else:
            # 意图清晰，直接生成prompt
            return self.generate_direct_prompt(user_input)
    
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
    
    def copy_result(self):
        """复制结果到剪贴板"""
        result_content = self.result_text.get("1.0", tk.END).strip()
        if result_content:
            self.root.clipboard_clear()
            self.root.clipboard_append(result_content)
            self.status_var.set("已复制到剪贴板")
        else:
            messagebox.showwarning("警告", "没有可复制的内容")
    
    def clear_all(self):
        """清空所有内容"""
        self.input_text.delete("1.0", tk.END)
        self.result_text.delete("1.0", tk.END)
        self.status_var.set("已清空")

def main():
    root = tk.Tk()
    app = InspirationHackerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()