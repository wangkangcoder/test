import numpy as np
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS
from PIL import Image
import random

# ==================== 1. 自定义关键词权重 ====================
# 手动构建一个词频字典，突出“合作”“非理性”等主题
text_dict = {
    # 核心概念
    "Human": 100,
    "AI": 100,
    "Collaboration": 90,
    "Coopetition": 85,
    "Cooperation": 80,
    "Competition": 70,  # 保留“竞争”但权重略低
    "Symbiosis": 75,
    "Synergy": 70,

    # 人类独特优势（非理性相关）
    "Irrationality": 85,
    "Creativity": 82,
    "Intuition": 78,
    "Empathy": 75,
    "Curiosity": 72,
    "Emotion": 70,
    "Abduction": 68,  # 溯因推理
    "Judgment": 74,
    "Unpredictability": 66,

    # AI 优势（理性相关）
    "Rationality": 80,
    "Efficiency": 75,
    "Precision": 72,
    "Scale": 70,
    "Automation": 68,
    "Algorithm": 74,
    "Optimization": 69,

    # 合作相关的关键词
    "Trust": 76,
    "Transparency": 68,
    "Adaptation": 65,
    "Common Ground": 64,
    "Mutual Learning": 66,
    "Human Agency": 70,

    # 其他关联词
    "Innovation": 72,
    "Future": 68,
    "Ethics": 60,
    "Responsibility": 62,
}


# ==================== 2. 颜色函数：区分人类（蓝）与 AI（橙） ====================
# 根据单词选择颜色，可自定义规则
def color_func(word, **kwargs):
    # 人类相关词汇（非理性、创造力、情感等）使用蓝色系
    human_keywords = ["Human", "Irrationality", "Creativity", "Intuition", "Empathy",
                      "Curiosity", "Emotion", "Abduction", "Judgment", "Unpredictability",
                      "Trust", "Common Ground", "Human Agency"]
    if word in human_keywords or any(h in word for h in human_keywords):
        # 蓝色系 (R,G,B)
        return "hsl(210, 80%, 45%)"  # 亮蓝
    else:
        # AI 相关词汇使用橙色系
        return "hsl(30, 90%, 55%)"  # 橙色


# ==================== 3. 生成词云（矩形基础版） ====================
# 使用默认矩形形状，如果不想要自定义形状，直接使用这个
wc = WordCloud(
    width=1200,
    height=800,
    background_color="white",
    max_words=100,
    colormap=None,  # 颜色由 color_func 自定义
    color_func=color_func,
    stopwords=STOPWORDS,
    random_state=42,
    relative_scaling=0.5,
    prefer_horizontal=0.7
)

# 生成词云（从字典）
wc.generate_from_frequencies(text_dict)

# ==================== 4. 可选：使用自定义形状（例如大脑轮廓） ====================
# 如果你有形状图片（黑白轮廓，白色背景），可以这样使用
# 示例：从本地文件读取形状
# mask = np.array(Image.open("brain_mask.png"))   # 替换为你的图片路径
# wc = WordCloud(mask=mask, ...)  # 其他参数同上
# 注意：如果 mask 形状复杂，可能需要调整字体大小

# ==================== 5. 显示并保存图片 ====================
plt.figure(figsize=(12, 8))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title("Human-AI Coopetition: Beyond Competition, Toward Symbiosis", fontsize=16)
plt.tight_layout(pad=0)
# 保存图片（高清）
plt.savefig("human_ai_wordcloud.png", dpi=300, bbox_inches="tight")
plt.show()

print("词云图已保存为 human_ai_wordcloud.png")