#!/usr/bin/env python3
"""
Inspiration Hacker - 光速生成Prompt的AI助手
"""

class InspirationHacker:
    def __init__(self):
        self.default_tools = {
            'text': 'ChatGPT-4',
            'image': 'Midjourney',
            'code': 'Python'
        }
    
    def analyze_clarity(self, user_input):
        """分析用户输入的清晰度"""
        # 简单的关键词分析
        vague_keywords = ['好玩', '有趣', '随便', '看看', '想做', '可以']
        clear_keywords = ['赛博朋克', '头像', 'logo', '故事', '代码', '游戏', '海报', '文案']
        
        words = user_input.lower().split()
        
        vague_count = sum(1 for word in vague_keywords if word in user_input.lower())
        clear_count = sum(1 for word in clear_keywords if word in user_input.lower())
        
        # 计算清晰度比例
        total_keywords = vague_count + clear_count
        if total_keywords == 0:
            return 0.3  # 默认较低清晰度
        
        clarity_score = clear_count / total_keywords if total_keywords > 0 else 0
        
        # 考虑输入长度等因素
        if len(user_input.strip()) < 10:
            clarity_score *= 0.8
        
        return min(clarity_score, 1.0)
    
    def generate_prompt(self, user_input, tool_type='image'):
        """根据用户输入生成Prompt"""
        clarity = self.analyze_clarity(user_input)
        
        if clarity < 0.6:
            # 意图模糊，提供选项
            return self.generate_options(user_input)
        else:
            # 意图清晰，直接生成Prompt
            return self.generate_direct_prompt(user_input, tool_type)
    
    def generate_options(self, user_input):
        """为模糊意图生成选项"""
        options = {
            'A': f"文字内容生成 - 基于'{user_input}'的文字创作",
            'B': f"图像设计 - 基于'{user_input}'的视觉创作", 
            'C': f"代码实现 - 基于'{user_input}'的功能开发"
        }
        
        prompt = f"""# ❓ 意图不够清晰 - 二选一抢答模式
用户说："{user_input}"
太泛了，我给你2个具体的画面选项：

A. {options['A']}
B. {options['B']}
C. {options['C']}

选一个，我立刻给指令。

或者重新描述你的具体需求，我直接生成Prompt。
"""
        return prompt
    
    def generate_direct_prompt(self, user_input, tool_type='image'):
        """直接生成Prompt"""
        if tool_type == 'image':
            return self._generate_image_prompt(user_input)
        elif tool_type == 'text':
            return self._generate_text_prompt(user_input)
        elif tool_type == 'code':
            return self._generate_code_prompt(user_input)
        else:
            # 自动判断类型
            if any(word in user_input.lower() for word in ['画', '图', '像', '海报', 'logo', '设计']):
                return self._generate_image_prompt(user_input)
            elif any(word in user_input.lower() for word in ['写', '故事', '文案', '文章', '对话']):
                return self._generate_text_prompt(user_input)
            elif any(word in user_input.lower() for word in ['代码', '程序', '网站', '游戏', '功能']):
                return self._generate_code_prompt(user_input)
            else:
                return self._generate_image_prompt(user_input)  # 默认图像
    
    def _generate_image_prompt(self, user_input):
        """生成图像Prompt"""
        inspiration_name = user_input.replace(' ', '_').title()[:30]
        
        prompt = f"""# ⚡️ {inspiration_name} - MVP起步指令
> **目标工具**：{self.default_tools['image']}
> **预判需求**：基于"{user_input}"生成视觉内容

## 1. Role (赋予灵魂)
你现在是顶级视觉设计师和创意总监。

## 2. The Command (一键执行)
{user_input}. 高质量，细节丰富，专业构图，{self._get_image_style_hints(user_input)}

## 3. Quick Fix (快速微调)
如果出来的效果太普通，对它说："增加更多视觉冲击力，提升对比度，强化主题元素"
如果出来的效果太复杂，对它说："简化构图，突出核心概念，减少杂乱元素"
"""
        return prompt
    
    def _generate_text_prompt(self, user_input):
        """生成文本Prompt"""
        inspiration_name = user_input.replace(' ', '_').title()[:30]
        
        prompt = f"""# ⚡️ {inspiration_name} - MVP起步指令
> **目标工具**：{self.default_tools['text']}
> **预判需求**：基于"{user_input}"生成文本内容

## 1. Role (赋予灵魂)
你现在是顶级文案策划和内容创作者。

## 2. The Command (一键执行)
{user_input}. 要求内容有吸引力，结构清晰，语言生动，{self._get_text_style_hints(user_input)}

## 3. Quick Fix (快速微调)
如果出来的效果太正式，对它说："使用更轻松、更口语化的语气"
如果出来的效果太随意，对它说："使用更专业、更正式的语气"
"""
        return prompt
    
    def _generate_code_prompt(self, user_input):
        """生成代码Prompt"""
        inspiration_name = user_input.replace(' ', '_').title()[:30]
        
        prompt = f"""# ⚡️ {inspiration_name} - MVP起步指令
> **目标工具**：{self.default_tools['code']}
> **预判需求**：基于"{user_input}"生成代码实现

## 1. Role (赋予灵魂)
你现在是顶级全栈开发工程师和架构师。

## 2. The Command (一键执行)
{user_input}. 提供完整可运行的代码，包含注释和使用说明，{self._get_code_style_hints(user_input)}

## 3. Quick Fix (快速微调)
如果出来的效果太复杂，对它说："简化实现，提供最小可行版本(MVP)"
如果出来的效果太简单，对它说："增加错误处理和边界情况考虑"
"""
        return prompt
    
    def _get_image_style_hints(self, user_input):
        """根据输入生成图像风格提示"""
        if '赛博朋克' in user_input:
            return "霓虹色调，赛博朋克风格，高对比度，未来科技感"
        elif '复古' in user_input:
            return "复古风格，胶片质感，怀旧色调"
        elif '简约' in user_input:
            return "极简主义，干净构图，留白设计"
        elif '梦幻' in user_input:
            return "梦幻氛围，柔和色调，空灵感觉"
        else:
            return "专业摄影，高质量渲染，视觉冲击力"
    
    def _get_text_style_hints(self, user_input):
        """根据输入生成文本风格提示"""
        if '故事' in user_input:
            return "情节引人入胜，人物形象鲜明，语言生动"
        elif '文案' in user_input:
            return "有说服力，吸引眼球，简洁有力"
        elif '对话' in user_input:
            return "自然流畅，符合人物性格，情境感强"
        else:
            return "逻辑清晰，语言生动，易于理解"
    
    def _get_code_style_hints(self, user_input):
        """根据输入生成代码风格提示"""
        if '网站' in user_input:
            return "响应式设计，现代前端技术，用户体验友好"
        elif '游戏' in user_input:
            return "模块化设计，易扩展，性能优化"
        elif '工具' in user_input:
            return "功能完整，错误处理完善，使用说明清晰"
        else:
            return "代码规范，注释完整，易于维护"


def main():
    hacker = InspirationHacker()
    
    # 从命令行参数或标准输入获取用户输入
    import sys
    if len(sys.argv) > 1:
        user_input = ' '.join(sys.argv[1:])
    else:
        user_input = input("请输入你的创意想法: ")
    
    result = hacker.generate_prompt(user_input)
    print(result)


if __name__ == "__main__":
    main()