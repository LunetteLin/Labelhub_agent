from typing import List, Dict, Any
from pydantic import BaseModel

class PresetTemplate(BaseModel):
    task_type: str
    description: str
    prompt_template: str
    recommended_dimensions: List[str]

PRESET_TEMPLATES = [
    PresetTemplate(
        task_type="customer_service_qa",
        description="客服对话质检：适合电商、售后等客服聊天记录的自动审核。",
        prompt_template="你是一个严格的客服质检专家。请仔细阅读以下客服回复，判断其是否解决了用户问题，且语气是否专业礼貌。如果出现辱骂、推诿、泄露隐私等情况，必须严厉扣分。",
        recommended_dimensions=["relevance (问题相关度)", "politeness (服务态度)", "accuracy (解答准确性)"]
    ),
    PresetTemplate(
        task_type="content_safety",
        description="内容安全审核：适合 UGC（用户生成内容）、评论区、论坛帖子的合规性排查。",
        prompt_template="你是一名网络内容安全审核员。请检查以下文本中是否包含涉黄、涉暴、涉政、广告引流或人身攻击等违规内容。对于任何擦边或明确违规的内容，必须零容忍。",
        recommended_dimensions=["security (安全合规)", "spam_detection (广告检测)", "toxicity (恶意程度)"]
    ),
    PresetTemplate(
        task_type="translation_eval",
        description="翻译质量评估：适合多语言翻译结果的校对与打分。",
        prompt_template="你是一名资深的双语翻译校对。请对比原文与译文，评估译文是否准确传达了原文含义，是否存在漏译、机翻痕迹严重，以及是否符合目标语言的地道表达习惯。",
        recommended_dimensions=["faithfulness (忠实原文)", "fluency (表达流畅度)", "terminology (专业术语准确性)"]
    ),
    PresetTemplate(
        task_type="code_generation",
        description="代码生成评估：适合 AI 编程、代码辅助生成任务的可用性审核。",
        prompt_template="你是一个高级资深软件工程师。请审查提交的代码片段。你需要判断代码是否能正常运行、是否有明显的 Bug、是否遵循了良好的代码规范，以及时间空间复杂度是否合理。",
        recommended_dimensions=["correctness (逻辑正确性)", "readability (代码可读性)", "performance (性能与复杂度)"]
    ),
    PresetTemplate(
        task_type="image_classification",
        description="图片分类审核 (多模态)：适合图片内容识别、违规图片排查。",
        prompt_template="你是一个图像识别专家。请仔细观察这张图片，判断它是否属于预期的分类。如果有任何涉黄、血腥、暴力等不适宜内容，请在安全性维度上给出极低分。",
        recommended_dimensions=["accuracy (分类准确度)", "clarity (图像清晰度)", "security (安全合规)"]
    ),
    PresetTemplate(
        task_type="ocr_extraction",
        description="图片 OCR 提取核对 (多模态)：适合图片文字提取结果的校对。",
        prompt_template="你是一个 OCR 质检员。请查看这张包含文字的图片。请重点审核文字是否清晰可见，并且是否存在涂抹、遮挡等影响阅读的情况。",
        recommended_dimensions=["readability (文字可读性)", "completeness (信息完整度)"]
    )
]

def get_all_presets() -> List[Dict[str, Any]]:
    return [preset.model_dump() for preset in PRESET_TEMPLATES]
