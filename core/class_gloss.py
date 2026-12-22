"""Chinese titles for NDF classes (table names).

Base vocabulary comes from meaning_auto.TOKENS (the property gloss table).
Class names need extra nouns/verbs (descriptor, module, unit, GFX, ...) and a
few overrides (e.g. `roll` is 判定 in rule names, not 横滚).

    python core\\class_gloss.py            # print all non-curated class titles
    python core\\class_gloss.py --check    # list untranslated tokens

All composed titles are *glosses* (直译) — mark them as such in the UI.
"""
import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meaning_auto as MA

_BASE = {k.lower(): v for k, v in MA.TOKENS.items()}

# corrections where the property gloss reads wrong in a class name
OVERRIDE = {
    "critical": "致命", "roll": "判定", "show": "展示", "room": "厅",
    "cosmetic": "外观", "acknow": "语音", "wargame": "战争游戏", "gfx": "图形",
    "desc": "描述", "unite": "单位", "depiction": "外观", "etiquette": "标签",
    "pitch": "俯仰", "roll_": "横滚",
}

# tokens that do not occur in property names (or are missing from meaning_auto)
MISSING = {
    "wargame": "战争游戏", "cosmetic": "外观", "transform": "变换", "eug": "EUG",
    "room": "厅", "carriage": "挂载", "call": "调用", "context": "上下文",
    "container": "容器", "intrinsic": "固有", "ndf": "NDF", "float": "浮点",
    "string": "字符串", "holder": "持有者", "integer": "整数", "die": "阵亡",
    "current": "当前", "enum": "枚举", "accesser": "访问器", "shooting": "射击",
    "wide": "宽", "connoisseur": "行家", "gdc": "GDC", "general": "通用",
    "hq": "总部", "intel": "情报", "guided": "制导", "modification": "修改",
    "dico": "词典", "function": "函数", "ruse": "诡计", "chrono": "计时",
    "mouse": "鼠标", "porting": "挂载点", "transformation": "变换", "tfs": "TFS",
    "post": "后", "bool": "布尔", "or": "或", "equals": "等于", "boolean": "布尔",
    "armure": "装甲", "barycentre": "重心", "script": "脚本", "stream": "流",
    "constraints": "约束", "multiple": "多", "behaviour": "行为", "popup": "弹窗",
    "element": "元素", "transition": "过渡", "access": "访问", "infos": "信息",
    "pinnable": "可固定", "compare": "比较", "bombardier": "轰炸机",
    "modify": "修改", "alias": "别名", "tree": "树", "bomb": "炸弹",
    "skeletal": "骨骼", "builder": "构建器", "strike": "打击", "lose": "失去",
    "declaration": "声明", "select": "选择", "halo": "光环", "follower": "跟随",
    "animated": "动画", "hinge": "铰链", "simultaneous": "同时", "software": "软件",
    "meta": "元", "hierarchical": "层级", "ase": "ASE", "skeleton": "骨架",
    "identification": "识别", "composition": "组成", "additional": "附加",
    "tags": "标签", "reco": "侦察", "modular": "模块化", "degat": "伤害",
    "db": "数据库", "writer": "写入器", "motion": "运动", "consumption": "消耗",
    "piggy": "存钱罐", "bank": "银行", "watch": "观察", "city": "城市",
    "continuous": "持续", "mvt": "移动", "carousel": "转盘", "entry": "条目",
    "launcher": "发射器", "vector": "向量", "change": "变化", "currency": "货币",
    "apparence": "外观", "commandement": "指挥", "caterpillar": "履带",
    "pose": "姿态", "torso": "躯干", "twister": "扭转", "helico": "直升机",
    "maniability": "操控性", "saving": "保存", "attributes": "属性",
    "alert": "警报", "evaluation": "评估", "under": "下", "properties": "属性",
    "groupable": "可编组", "face": "面", "cam": "镜头", "perspective": "透视",
    "pre": "预", "follow": "跟随", "quantized": "量化", "harass": "骚扰",
    "mimetic": "拟态", "arrival": "到达", "invite": "邀请", "airport": "机场",
    "technologie": "技术", "mountain": "山地", "new": "新", "objective": "目标",
    "drawing": "绘制", "straight": "直", "point": "点", "cloud": "云",
    "provider": "提供者", "cmd": "命令", "serializer": "序列化器",
    "switch": "切换", "constants": "常量", "resolve": "解析", "mw": "MW",
    "generation": "生成", "format": "格式", "cadre": "框", "lo": "LoS", "s": "",
    "feedbacks": "反馈", "artillerie": "炮兵", "dca": "防空", "decks": "牌组",
    "wreckage": "残骸", "i": "I", "u": "U", "d": "D", "g": "G", "n": "N",
    "p": "P", "32": "32",
}

# a few hand-written titles where token concatenation is misleading
HAND = {
    "TCriticalEffect_DieDieDie": "致命效果·即死",
    "TShowRoomNdfDeckPack": "展示厅 NDF 牌组包",
    "TShowRoomNdfDeck": "展示厅 NDF 牌组",
    "TShowRoomDeckRuleManager": "展示厅牌组规则管理器",
    "TShowRoomDeckSerializer": "展示厅牌组序列化器",
    "TShowRoomNdfDeckManager": "展示厅 NDF 牌组管理器",
    "TUITacticalShootingLoSResource": "UI 战术射击视野(LoS)资源",
    "TLabelTransformPreTranslate": "标签变换·预平移",
    "TLabelTransformPostTranslate": "标签变换·后平移",
    "TLabelTransformFaceCam": "标签变换·朝向镜头",
    "TLabelTransformFakePerspective": "标签变换·伪透视",
    "TLabelTransformPixelConstant": "标签变换·像素常量",
    "TLabelTransformPostTranslateForArea": "标签变换·区域后平移",
    "TLabelTransformScaleAsInterface": "标签变换·随界面缩放",
    "TLabelTransformVerticalFollowView": "标签变换·垂直跟随视图",
    "TAcknowUnitDescriptor": "单位语音应答描述符",
    "TAcknowHQIntelDescriptor": "总部情报语音应答描述符",
    "TAcknowHQIntelContainerDescriptor": "总部情报语音应答容器描述符",
    "TAcknowUnitContainerDescriptor": "单位语音应答容器描述符",
    "TSoundHappening": "声音动作事件",
    "TFiringHappening": "开火动作事件",
    "TBombHappening": "炸弹动作事件",
    "TSelectHappening": "选择动作事件",
    "TMimeticWorldDescriptor": "拟态世界描述符",
    "TPiggyBankDescriptor": "存钱罐描述符（开发用）",
    "TPinnableValue": "可固定值（pin 值）",
    "TConstantFloat": "浮点常量",
    "TConstantInteger": "整数常量",
    "TConstantWideString": "宽字符串常量",
    "TConstantBool": "布尔常量",
    "TConstantString": "字符串常量",
    "TLimitationPerUnit": "每单位数量限制",
    "TResourceAnimationMapHolder": "资源动画映射持有者",
    "TMultipleResourceAnimationMapHolder": "多资源动画映射持有者",
    "TSequenceGeneratorDescriptor_Wargame": "战争游戏·序列生成器描述符",
    "TUnitIdleManagerWatchForwardDescriptor": "单位待机管理器·前向观察描述符",
    "TEnumUnitTypeForPool": "池用单位类型枚举",
    "TMacroActionDescriptor_AirStrike": "宏动作描述符·空袭",
    "TCosmeticSetToPoseOperatorDesc": "外观·设置姿态操作符描述",
    "TCosmeticCaterpillarTrackOperatorDesc": "外观·履带行动作操作符描述",
    "TCosmeticWheelsOperatorDesc": "外观·车轮操作符描述",
    "TGFxInstanceDirectRenderHandler": "GFX 实例直接渲染处理器",
    "TModernWarfareTestMoralRollRule": "现代战争·士气判定规则",
    "TModernWarfareHitRollRule": "现代战争·命中判定规则",
    "TModernWarfareVisibilityRollRule": "现代战争·可见性判定规则",
    "TModernWarfareDistanceMultiplierRollRuleDescriptor": "现代战争·距离倍率判定规则描述符",
    "TModernWarfareVisibilityRollRuleDescriptor": "现代战争·可见性判定规则描述符",
    "TGetFromContext_Float": "从上下文获取·浮点",
    "TGetFromContext_I32": "从上下文获取·I32",
    "TGetFromContext_U32": "从上下文获取·U32",
    "TGetFromContext_String": "从上下文获取·字符串",
    "TGetFromContext_Bool": "从上下文获取·布尔",
    "TEugBWideString": "EUG-B 宽字符串",
    "TEugBListPBaseClass": "EUG-B 列表基础类",
    "TEugBInteger": "EUG-B 整数",
    "TEugBFloat": "EUG-B 浮点",
    "TEugBBoolean": "EUG-B 布尔",
    "TEugBDicoPBaseClass": "EUG-B 词典基础类",
    "TAirplaneConstantesModernWarfareDescriptor": "现代战争·飞机常量描述符",
    "TTypeListForPlane": "飞机类型列表",
    "TGracePeriodStepForDeploiementTimer": "部署计时器·宽限步长",
    "TCriticalEffect_DisableShootInMotion": "致命效果·禁止行进间射击",
    "TSequenceCondition_CmdInDeck": "序列条件·命令在牌组中",
    "TInterfaceInGameResources": "界面·局内资源",
    "TWargameInGameLogicIATo3D": "战争游戏·局内逻辑 AI→3D",
    "TFireModuleDescriptor": "开火模块描述符",
}

_SPLIT = re.compile(r"[A-Z]+(?=[A-Z][a-z]|$)|[A-Z]?[a-z]+|[0-9]+|[A-Z]+")


def split_tokens(name):
    n = name[1:] if len(name) > 1 and name[0] == "T" and name[1].isupper() else name
    parts = []
    for seg in re.split(r"[_\s]+", n):
        parts += _SPLIT.findall(seg)
    return parts


def _gloss_segment(seg, missing):
    out = []
    for t in _SPLIT.findall(seg):
        k = t.lower()
        zh = OVERRIDE.get(k) or MISSING.get(k) or _BASE.get(k)
        if zh is None:
            missing.append(t)
            out.append(t)
        else:
            out.append(zh)
    return "".join(out)


def gloss(cls):
    """Return (chinese_title, missing_tokens, is_hand). Underscore parts join with ·"""
    if cls in HAND:
        return HAND[cls], [], True
    n = cls[1:] if len(cls) > 1 and cls[0] == "T" and cls[1].isupper() else cls
    missing = []
    parts = [_gloss_segment(seg, missing) for seg in re.split(r"[_\s]+", n) if seg]
    return "·".join(p for p in parts if p), missing, False


if __name__ == "__main__":
    import json
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import table_store as TS
    st = TS.TableStore()
    oth = st.tables()["others"]
    allmissing = {}
    for x in oth:
        zh, miss, hand = gloss(x["id"])
        for m in miss:
            allmissing[m] = allmissing.get(m, 0) + 1
        if "--check" not in sys.argv:
            print("%5d %-48s %s" % (x["count"], x["id"], zh))
    if "--check" in sys.argv:
        print("missing tokens:", allmissing)
        print("classes:", len(oth))
    else:
        print("missing tokens:", allmissing)
