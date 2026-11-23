import sys; import os; sys.path.insert(0,os.path.dirname(__file__))
from brandlib import *
from PIL import Image, ImageDraw
LIGHT=(242,232,252); GRN=(46,160,90); RED=(220,70,70); GREY=(120,110,140)
def canvas():
    im=Image.new("RGBA",(W,H),CREAM+(255,)); d=ImageDraw.Draw(im)
    for y in range(30,H,60):
        for x in range(30,W,60): d.ellipse((x-3,y-3,x+3,y+3),fill=(240,225,200))
    return im

DJ="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SYM=set("✓✗→≤≥–")
def mtext(d,xy,txt,size,fill,anchor=None):
    f1=font(ZC,size); f2=font(DJ,int(size*0.9))
    if anchor=="mm":
        wtot=sum(d.textlength(c,font=(f2 if c in SYM else f1)) for c in txt)
        x=xy[0]-wtot/2; y=xy[1]
        for c in txt:
            f=f2 if c in SYM else f1
            d.text((x,y),c,font=f,fill=fill,anchor="lm"); x+=d.textlength(c,font=f)
        return
    x,y=xy
    for c in txt:
        f=f2 if c in SYM else f1
        d.text((x,y+(size*0.08 if c in SYM else 0)),c,font=f,fill=fill); x+=d.textlength(c,font=f)

def wrap(text,f,maxw):
    lines=[];
    for para in text.split("\n"):
        cur=""
        for ch in para:
            if ImageDraw.Draw(Image.new("RGB",(1,1))).textlength(cur+ch,font=f)>maxw:
                lines.append(cur); cur=ch
            else: cur+=ch
        lines.append(cur)
    return lines
def box(im,x,y,w,h,fill=WHITE,r=28,title=None,tcol=PUR,items=None,size=30,bullet="•",tsize=40,shadow=10):
    P=panel(w,h,fill=fill,r=r,border=5,shadow=shadow); im.alpha_composite(P,(x,y)); d=ImageDraw.Draw(im)
    cy=y+22
    if title:
        f=font(ZC,tsize); d.text((x+28,cy),title,font=f,fill=tcol); cy+=tsize+18
    if items:
        f=font(ZC,size)
        for it in items:
            b=bullet
            ls=wrap(it,f,w-90)
            for i,l in enumerate(ls):
                if i==0 and b: mtext(d,(x+28,cy),b,size,tcol)
                mtext(d,(x+64,cy),l,size,INK); cy+=size+10
            cy+=6
    return cy
def arrow(d,x1,y1,x2,y2,col=INK,w=8,head=22):
    import math
    d.line((x1,y1,x2,y2),fill=col,width=w)
    a=math.atan2(y2-y1,x2-x1)
    p=[(x2,y2),(x2-head*math.cos(a-0.45),y2-head*math.sin(a-0.45)),(x2-head*math.cos(a+0.45),y2-head*math.sin(a+0.45))]
    d.polygon(p,fill=col)
def header(im,title,sub,tag,tagcol):
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,170),fill=PUR)
    for y in range(25,170,50):
        for x in range(25,W,50): d.ellipse((x-3,y-3,x+3,y+3),fill=DOT)
    d.line((0,170,W,170),fill=INK,width=8)
    t=sticker_text(title,74,WHITE,stroke=7,shadow=7); im.alpha_composite(t,(60,30))
    mtext(d,(64,30+t.height+4),sub,30,YEL)
    tg=panel(int(d.textlength(tag,font=font(ZC,34)))+56,64,fill=tagcol,r=32,border=5,shadow=7)
    ImageDraw.Draw(tg).text((28,12),tag,font=font(ZC,34),fill=WHITE)
    im.alpha_composite(tg,(W-tg.width-60,52))
def footer(im,txt="ip-game-pv-workflow · 小金鱼箱子"):
    d=ImageDraw.Draw(im); f=font(ZC,24); d.text((W-60-d.textlength(txt,font=f),H-46),txt,font=f,fill=GREY)
def save(im,name): im.convert("RGB").save(f"out/{name}.png",optimize=True)

import os; os.makedirs("out",exist_ok=True)
PH={"前期":(130,56,200),"制作":(255,133,0),"后期":(46,140,200),"发行":(46,160,90),"系统":(90,24,154)}

STAGES=[
("00","立项简报","pv-00-brief","前期","在动手之前，把会影响全局的决定一次定清",
 ["你的想法","真实故事","产品现状"],
 ["问出情感锚点（你的原话）","列出产品真有的卖点","定交付规格：哪些渠道、哪些版本","合规预检 + 核验工具能不能下载"],
 ["立项简报","写进 PV进度.md"],
 ["情感锚点原话已记录","卖点都是已实现功能","渠道冲突已标注处理方式","工具能力已核验"],
 ["F01 工具没核验就生成","F11 比赛规则临场才查","F12 渠道冲突事后才理清"],None),
("01","结构脚本","pv-01-script","前期","把想法变成精确到秒的时间结构",
 ["立项简报","目标时长"],
 ["做节拍表：每段几秒、讲什么","列镜头清单：来源 + 是否必需","定字幕：全片 ≤5 句","给出歌词规格"],
 ["节拍表","镜头清单","歌词规格"],
 ["总时长等于交付规格","玩法镜头全部真实","实机镜头都标了「必需」","用户确认节拍表"],
 ["F02 先写 4 分钟歌再砍","F03 时长反复改","F04 字幕加了又删","F06 镜头做完才问要不要"],"脚本锁定"),
("02","歌词","pv-02-lyrics","制作","豆包写，Claude 挑刺：写和审分开",
 ["歌词规格","情感锚点"],
 ["按模板让豆包写初稿","逐条审：原创、叙事、AI 味、韵脚","追问只有你能答的问题","最多 3 轮就停"],
 ["定稿歌词","Style 栏"],
 ["你的原话已入词","核心复唱词原创","胜利没有提前出现","符合歌词规格"],
 ["F02 歌词超出时长预算"],None),
("03","音乐","pv-03-music","制作","生成、混音，再按节拍剪到刚好的长度",
 ["定稿歌词","节拍表"],
 ["写 prompt：方括号标签 + 动态","单变量迭代，用耳朵挑","下载 WAV 和分轨，混音到 -14 LUFS","测节拍，剪辑点落在强拍上"],
 ["成品音频","时间点表（测量得出）"],
 ["时长与节拍表一致","剪辑点听不出接缝","音效不突兀","时间点来自测量"],
 ["F08 字幕时间靠猜","F13 鸭叫太吓人"],"音乐锁定"),
("04","素材采集","pv-04-footage","制作","只拍清单里的镜头，到手立刻审片",
 ["镜头清单"],
 ["AI 视频：只讲故事，不冒充玩法","实机：seed + 操作序列，可复现","Codex 任务卡：一卡一镜头","写素材日志 + 外发安全检查"],
 ["素材文件","素材日志"],
 ["必需镜头全部到位","无乱码糊帧","与故事一致","无任何凭证外泄"],
 ["F06 任务卡太粗","F07 乱码画面进成片","F09 第 5 名拆台","F10 链接带 token"],None),
("05","剪辑","pv-05-edit","后期","先把内容剪对：顺序、节奏、关键字幕",
 ["素材日志","时间点表","节拍表"],
 ["以音乐为时间轴，切点对齐强拍","按时间码收集意见","一批意见一次改完","输出剪辑决策表 EDL"],
 ["粗剪 v1、v2…","EDL"],
 ["前 3 秒看懂是什么","字幕与演唱一致","没有废片混入","2 版内达到画面锁定"],
 ["F14 字幕遮脸"],"画面锁定"),
("06","品牌包装","pv-06-brand","后期","不动结构，让每一帧都认得出是你",
 ["锁定的画面","品牌套件"],
 ["窗口框 + 角标 logo","统一字体、色板、硬阴影","卡片动效跟着节拍","片尾署名：主创 + AI 协作"],
 ["品牌版成片"],
 ["任意一帧认得出品牌","logo 不压窗口","署名经你确认","手机上看得清"],
 ["F04 字幕样式没规范","F05 logo 反复调","F14 字幕撞车"],None),
("07","封面","pv-07-cover","后期","定一个主视觉，适配所有比例，用模拟信息流来选",
 ["成片","品牌套件","对标作品"],
 ["先定画面来源 + 主视觉（IP 锚点 + 游戏元素）","用模板脚本出 3 个方向候选","拼模拟信息流，和对标作品并排比","选定后改一轮，导出 3:4 / 16:9 / 1:1"],
 ["各比例封面","封面模板脚本"],
 ["主视觉含完整 IP 锚点","模拟信息流里一眼找得到","各比例风格一致","迭代不超过 2 轮"],
 ["F19 只差光线的版本出了 4 张"],None),
("08","交付与发行","pv-08-release","发行","按计划发出去，再用数据复盘",
 ["成片","封面","交付规格"],
 ["输出各渠道版本（正片 / 网站 / 预告）","首发平台：话题、后缀、合集、置顶","群、私信、站外渠道","24 小时、7 天数据复盘"],
 ["已发布作品","运行记录"],
 ["所有版本已交付","活动话题选对了","文案无利益诱导","已安排复盘"],
 ["F11 只加了普通标签","F12 商单与参赛冲突"],None),
]
for code,name,skill,ph,goal,inp,steps,out,gates,fails,lock in STAGES:
    im=canvas(); header(im,f"阶段 {int(code)} · {name}",f"{skill}　｜　{goal}",ph,PH[ph]); d=ImageDraw.Draw(im)
    y=220; h=430
    box(im,60,y,380,h,fill=LIGHT,title="输入",items=inp,size=32)
    box(im,520,y,840,h,fill=WHITE,title="做什么",items=[f"{i+1}. {s}" for i,s in enumerate(steps)],bullet="",size=34)
    box(im,1440,y,420,h,fill=(255,236,200),title="产出",tcol=ORA,items=out,size=32)
    arrow(d,452,y+h/2,508,y+h/2); arrow(d,1372,y+h/2,1428,y+h/2)
    y2=700; h2=320
    gw=1100 if fails else 1800
    box(im,60,y2,gw,h2,fill=(255,250,215),title="关卡：全部通过才进入下一步",tcol=(150,110,0),items=gates,bullet="✓",size=30)
    if fails:
        box(im,1200,y2,660,h2,fill=(255,228,228),title="在防哪些坑",tcol=RED,items=fails,bullet="!",size=30)
    if lock:
        s=sticker_text(f"通过即{lock}",40,YEL,stroke=6,shadow=6); im.alpha_composite(s,(1440+210-s.width//2,y+h-s.height-30))
    footer(im); save(im,f"stage-{code}")

# overview
im=canvas(); header(im,"IP 游戏宣传 PV 工作流","一个人 + 一群 AI ｜ 决策前置 · 三个锁定点 · 失败驱动进化","总览",PH["系统"]); d=ImageDraw.Draw(im)
lanes=[("前期",PH["前期"],[("0 立项简报",""),("1 结构脚本","")],"脚本锁定"),
       ("制作",PH["制作"],[("2 歌词",""),("3 音乐",""),("4 素材采集","与 2、3 并行")],"音乐锁定"),
       ("后期",PH["后期"],[("5 剪辑",""),("6 品牌包装","与 7 并行"),("7 封面","")],"画面锁定"),
       ("发行",PH["发行"],[("8 交付与发行",""),("复盘 → 进化","")],None)]
x=60; cw=420
for i,(nm,col,items,lock) in enumerate(lanes):
    P=panel(cw,760,fill=WHITE,r=30,border=5); im.alpha_composite(P,(x,220))
    d.rounded_rectangle((x,220,x+cw-1,300),radius=30,fill=col,outline=INK,width=5); d.rectangle((x+5,270,x+cw-6,300),fill=col)
    d.line((x,300,x+cw-1,300),fill=INK,width=5)
    d.text((x+cw/2,260),nm,font=font(ZC,46),fill=WHITE,anchor="mm")
    yy=340
    for t,note in items:
        b=panel(cw-60,110,fill=LIGHT,r=24,border=4,shadow=7); im.alpha_composite(b,(x+30,yy))
        mtext(d,(x+30+(cw-60)/2,yy+(40 if note else 55)),t,40,INK,anchor="mm")
        if note: d.text((x+30+(cw-60)/2,yy+85),note,font=font(ZC,26),fill=ORA,anchor="mm")
        yy+=140
    if lock:
        s=sticker_text("🔒"[0:0]+lock,40,YEL,stroke=6,shadow=6); im.alpha_composite(s,(int(x+cw/2-s.width/2),900))
    if i<3: arrow(d,x+cw+6,600,x+cw+40,600,w=10,head=22)
    x+=cw+40
footer(im); save(im,"overview")

# collaboration
im=canvas(); header(im,"主导与分段如何协作","制片（主导）调度 → 分段执行 → 阶段报告 → 验收 → 你确认 → 记进度","协作",PH["系统"]); d=ImageDraw.Draw(im)
box(im,700,220,520,200,fill=PUR,title=None); d.text((960,290),"主导 Skill",font=font(ZC,56),fill=WHITE,anchor="mm"); d.text((960,365),"ip-game-pv-guide · 制片",font=font(ZC,30),fill=YEL,anchor="mm")
box(im,60,560,480,330,fill=LIGHT,title="1 调用分段",items=["读 PV进度.md","告诉你现在在哪一步","调用对应分段 Skill"],size=30)
box(im,720,560,480,330,fill=WHITE,title="2 分段执行",items=["只做本阶段的事","按关卡自查","交【阶段报告】"],size=30)
box(im,1380,560,480,330,fill=(255,250,215),title="3 验收",tcol=(150,110,0),items=["✓ 全过 → 讲给你听","✗ 没过 → 打回补做","跳过 → 记原因和风险"],bullet="",size=30)
arrow(d,550,725,708,725,w=10,head=26); arrow(d,1210,725,1368,725,w=10,head=26)
arrow(d,800,430,330,550,w=8); arrow(d,1620,550,1120,430,w=8)
mtext(d,(960,960),"4 你确认（锁定点必须你说「锁定」）→ 记进度 → 下一阶段",38,INK,anchor="mm")
footer(im); save(im,"collaboration")

# evolution
im=canvas(); header(im,"自进化系统","失败 → 案例 → 关卡 ｜ 有证据才改，你批准才生效","进化",PH["系统"]); d=ImageDraw.Draw(im)
nodes=[(300,380,"使用","做一个新 PV",LIGHT),(960,300,"收集信号","运行记录 · 吐槽 · Issues",WHITE),(1620,380,"pv-evolve","按证据门槛判断",(255,236,200)),
       (1620,760,"进化提案","改哪里 · 证据 · 风险",WHITE),(960,840,"你批准","批准 / 拒绝 / 暂缓",(255,250,215)),(300,760,"合入","Skill · 案例库 · 版本号",LIGHT)]
for cx,cy,t,s,fc in nodes:
    b=panel(440,150,fill=fc,r=30,border=5); im.alpha_composite(b,(cx-220,cy-75))
    d.text((cx,cy-22),t,font=font(ZC,46),fill=PUR,anchor="mm"); d.text((cx,cy+38),s,font=font(ZC,28),fill=INK,anchor="mm")
pairs=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0)]
import math
for a,b in pairs:
    x1,y1=nodes[a][0],nodes[a][1]; x2,y2=nodes[b][0],nodes[b][1]
    ang=math.atan2(y2-y1,x2-x1); dx,dy=math.cos(ang),math.sin(ang)
    ox=230 if abs(dx)>0.6 else 0; oy=85 if abs(dy)>0.6 else 0
    if a==1 or b==1 or a==4 or b==4: ox,oy=240,40
    arrow(d,x1+dx*ox,y1+dy*oy,x2-dx*ox,y2-dy*oy,w=9,head=26)
box(im,700,470,520,250,fill=(255,228,228),title="底线：只能加严",tcol=RED,items=["真实性 · 信息安全","你的决策权 · 平台合规"],bullet="",size=32,tsize=40)
footer(im); save(im,"evolution")
print("done")

# ===== ip-video-prompt =====
TEAL=(46,140,200)
# 1 flow
im=canvas(); header(im,"IP 视频导演 · 工作流程","ip-video-prompt　｜　IP 故事 → 分镜方案 → 你确认 → 生成 → 逐秒质检","工具",PH["系统"]); d=ImageDraw.Draw(im)
steps=[("讲故事","你分享 IP 故事\n三视图 · 设定",LIGHT),("提炼","身份 · 反差\n高光时刻",WHITE),("角色分层","锚点：必须稳定\n表现层：主动变化",WHITE),
       ("方案待确认稿","分镜表 · 提示词\n后期叠字清单",(255,236,200)),("你确认","不确认不生成",(255,250,215)),("生成 + 质检","逐秒审片 12 项\n输出素材日志",LIGHT)]
x0=60; bw=270; gap=36; yb=250
for i,(t,s,fc) in enumerate(steps):
    x=x0+i*(bw+gap)
    P=panel(bw,300,fill=fc,r=28,border=5); im.alpha_composite(P,(x,yb))
    c=sticker_text(str(i+1),56,YEL,fp=BA,stroke=6,shadow=6); im.alpha_composite(c,(x+bw//2-c.width//2,yb-40))
    d.text((x+bw/2,yb+80),t,font=font(ZC,38),fill=PUR,anchor="mm")
    for j,l in enumerate(s.split("\n")): d.text((x+bw/2,yb+150+j*44),l,font=font(ZC,28),fill=INK,anchor="mm")
    if i<5: arrow(d,x+bw+6,yb+150,x+bw+gap-2,yb+150,w=8,head=18)
box(im,60,640,880,370,fill=WHITE,title="模式一 · 独立成片",items=["一条约 14 秒的完整 IP 视频","适合方向 A：起源故事","6–9 个节拍，结尾英雄定格 + 文字安全区","可以直接发布"],size=30)
box(im,980,640,880,370,fill=(255,236,200),title="模式二 · PV 素材",tcol=ORA,items=["由 PV 素材阶段按镜头清单调用","分镜表多一列：PV 要用哪几秒","每个节拍能单独剪出来用","交素材日志：可用区间 / 废弃原因"],size=30)
footer(im); save(im,"ipv-1-flow")

# 2 text-carrier props
im=canvas(); header(im,"文字安全：不画带字的东西","规则写了「不生成文字」还出乱码？因为故事里的道具本身就带字","防坑 F16",(220,70,70)); d=ImageDraw.Draw(im)
rows=[("获奖","证书、奖状、牌匾","奖杯、奖牌、聚光灯、彩带"),("讲话、对白","对话气泡、字幕","张嘴口型 + 手势，后期配字"),
      ("排名、比分","排行榜、记分牌","站上高台、发光、人群反应"),("地点","招牌、路牌、海报","建筑轮廓、色彩氛围"),("产品、游戏","游戏 UI、手机屏幕","角色在游戏世界里的动作")]
cols=[(60,360,"故事里有",PUR,LIGHT),(440,700,"会被画成乱码",(220,70,70),(255,228,228)),(1160,700,"改成这样画",GRN,(225,245,230))]
for cx,cw,t,tc,fc in cols:
    P=panel(cw,90,fill=tc,r=24,border=5,shadow=7); im.alpha_composite(P,(cx,210)); d.text((cx+cw/2,255),t,font=font(ZC,40),fill=WHITE,anchor="mm")
for i,(a,b,c) in enumerate(rows):
    y=330+i*132
    for (cx,cw,_,tc,fc),txt,mark in zip(cols,(a,b,c),("","✗ ","✓ ")):
        P=panel(cw,110,fill=fc,r=22,border=4,shadow=6); im.alpha_composite(P,(cx,y))
        mtext(d,(cx+cw/2,y+55),mark+txt,34,INK,anchor="mm")
footer(im); save(im,"ipv-2-text-safety")

# 3 editability timeline
im=canvas(); header(im,"可剪辑性：PV 只用其中几秒","一条 14 秒的 AI 视频，PV 里可能只用 0.7 秒，要在生成前就规划好","防坑 F17",(220,70,70)); d=ImageDraw.Draw(im)
X0,X1,Y=120,1800,330; sec=(X1-X0)/14
d.text((X0,Y-100),"一条 AI 视频的时间轴（秒）",font=font(ZC,34),fill=PUR)
beats=[(0,1.2,"入场"),(1.2,3,"追不上"),(3,4.6,"扑腾"),(4.6,6.5,"回头"),(6.5,8.3,"振翅起飞"),(8.3,9.0,"转场"),(9.0,9.7,"脸部特写"),(9.7,12.6,"落地"),(12.6,14,"定格")]
for a,b,t in beats:
    use = t in ("振翅起飞","脸部特写","定格"); bad = t=="转场"
    fc = (255,210,63) if use else ((255,200,200) if bad else LIGHT)
    d.rounded_rectangle((X0+a*sec+3,Y,X0+b*sec-3,Y+120),radius=14,fill=fc,outline=INK,width=4)
    if b-a>=1: d.text((X0+(a+b)/2*sec,Y+60),t,font=font(ZC,26),fill=INK,anchor="mm")
    elif t=="脸部特写": d.text((X0+(a+b)/2*sec,Y-24),t,font=font(ZC,28),fill=INK,anchor="mm")
    else: d.text((X0+(a+b)/2*sec,Y+185),t,font=font(ZC,28),fill=(220,70,70),anchor="mm")
for s_ in range(0,15,2):
    d.text((X0+s_*sec,Y+140),str(s_),font=font(BA,28),fill=GREY,anchor="mm")
lg=[((255,210,63),"PV 要用的秒段（分镜表里提前标出）"),((255,200,200),"变形转场 → 会产生糊帧，不能定格"),(LIGHT,"其余片段：备用")]
for i,(c,t) in enumerate(lg):
    d.rounded_rectangle((X0,Y+230+i*56,X0+40,Y+270+i*56),radius=8,fill=c,outline=INK,width=3); mtext(d,(X0+60,Y+228+i*56),t,30,INK)
box(im,60,760,880,260,fill=(255,250,215),title="生成前",tcol=(150,110,0),items=["分镜表标出 PV 要用的秒段","节拍之间用硬切，不用变形溶解","要定格的表情留 ≥0.7 秒稳定画面"],size=30)
box(im,980,760,880,260,fill=LIGHT,title="生成后：素材日志",items=["可用区间 · 废弃区间及原因","与故事是否一致","建议用在 PV 的哪个镜头"],size=30)
footer(im); save(im,"ipv-3-editability")
print("ipv done")

# ===== ip-promo-cards =====
im=canvas(); header(im,"宣传卡片 · 一套素材用三处","ip-promo-cards　｜　品牌套件 + IP 形象 + 游戏内容 → 选模板 → 生成 → 校对 → 多用途导出","工具",PH["系统"]); d=ImageDraw.Draw(im)
ins=[("品牌套件","色值唯一来源"),("IP 形象","参考图 #1"),("游戏内容库","只用已实现的玩法")]
for i,(t,s_) in enumerate(ins):
    y=220+i*130; P=panel(330,105,fill=LIGHT,r=22,border=4,shadow=7); im.alpha_composite(P,(60,y))
    d.text((225,y+36),t,font=font(ZC,34),fill=PUR,anchor="mm"); d.text((225,y+76),s_,font=font(ZC,24),fill=INK,anchor="mm")
arrow(d,402,415,470,415,w=9,head=22)
mid=[("1 选模板","按用途：是什么 / 有什么不同 / 怎么玩"),("2 写提示词","品牌规范照抄 · 文案 ≤5 块 · 亮暗两版"),("3 生成筛选","每个模板 2 轮，每轮 2–4 张"),("4 逐张校对","逐字 · 事实 · 品牌 · 安全 · 缩略图")]
for i,(t,s_) in enumerate(mid):
    y=220+i*100; P=panel(820,82,fill=WHITE,r=20,border=4,shadow=6); im.alpha_composite(P,(480,y))
    d.text((510,y+41),t,font=font(ZC,32),fill=PUR,anchor="lm"); mtext(d,(700,y+24),s_,26,INK)
arrow(d,1312,415,1380,415,w=9,head=22)
outs=[("PV 素材","片名卡 · 玩法卡\n另备少字版做动画",(255,236,200)),("封面","小红书 3:4\nB 站 16:9 重新构图",(255,250,215)),("图文宣传","小红书 / 推特\n轮播图",(225,245,230))]
for i,(t,s_,fc) in enumerate(outs):
    y=220+i*130; P=panel(480,110,fill=fc,r=22,border=4,shadow=7); im.alpha_composite(P,(1390,y))
    d.text((1420,y+30),t,font=font(ZC,34),fill=ORA,anchor="lm")
    for j,l in enumerate(s_.split("\n")): d.text((1600,y+30+j*40),l,font=font(ZC,24),fill=INK,anchor="lm")
box(im,60,650,900,370,fill=(255,228,228),title="三条最容易翻车的规则",tcol=RED,items=["色值只从品牌套件复制，不在提示词里另写一套（F18）","小字容易错：步骤、命令、参数交给后期排版","教程卡只写步骤名，不出现真实 token 和账号"],bullet="!",size=29)
box(im,1000,650,860,370,fill=(255,250,215),title="关卡",tcol=(150,110,0),items=["覆盖三类：是什么 / 不同点 / 怎么玩","每张通过校对清单","导出全部规格（含 PV 少字版）","用户确认入选"],bullet="✓",size=29)
footer(im); save(im,"cards-1-flow")

im=canvas(); header(im,"宣传卡片 · 怎么选模板","先想清楚这张卡要讲什么，再选版式（方法来自塔塔的小红书封面模板库）","工具",PH["系统"]); d=ImageDraw.Draw(im)
tpl=[("VS 对决型","两种模式对比","真人 90 秒 vs Agent 180 秒","封面 · 图文首图",ORA),
     ("产品首发型","首次亮相、IP 介绍","追不上的鸭子，成了主角","PV 片名卡 · 封面",PUR),
     ("信息增量型","核心参数、数据","双赛道参数对比","图文内页",TEAL),
     ("标签墙型","特色关键词","追鸭 · 风暴收缩 · 发光井盖","PV 玩法卡 · 图文",GRN),
     ("清单型","步骤、流程","我的 Agent 接入 3 步","图文教程 · PV 玩法卡",(200,80,150))]
hdr=[("模板",60,330),("适合讲什么",410,380),("叠叠鸭例子",810,560),("主要用途",1390,470)]
for t,x,w in hdr:
    P=panel(w,70,fill=INK,r=18,border=4,shadow=5); im.alpha_composite(P,(x,210)); d.text((x+w/2,245),t,font=font(ZC,32),fill=WHITE,anchor="mm")
for i,(a,b,c,e,col) in enumerate(tpl):
    y=305+i*120
    for (t,x,w),txt,fc in zip(hdr,(a,b,c,e),(col,LIGHT,WHITE,(255,250,215))):
        P=panel(w,96,fill=fc,r=18,border=4,shadow=5); im.alpha_composite(P,(x,y))
        d.text((x+w/2,y+48),txt,font=font(ZC,34 if x==60 else 30),fill=WHITE if x==60 else INK,anchor="mm")
d.text((960,935),"每次至少做 3 张：产品首发型 + 对比或标签墙型 + 清单型",font=font(ZC,36),fill=PUR,anchor="mm")
d.text((960,990),"覆盖「是什么 / 有什么不同 / 怎么玩」",font=font(ZC,30),fill=INK,anchor="mm")
footer(im); save(im,"cards-2-templates")
print("cards done")

# ===== game-footage =====
im=canvas(); header(im,"游戏实机素材 · 两条路线","game-footage　｜　先核对凭证和版本，再录屏或演绎；先试拍一个镜头，确认尺度后再批量","工具",PH["系统"]); d=ImageDraw.Draw(im)
box(im,60,210,560,330,fill=(255,228,228),title="开工前（两条路线都要）",tcol=RED,items=["凭证放本地文件，不进对话、不分享","版本基线：先渲染一帧和线上对比","从镜头清单领取：时长、情绪、歌词"],bullet="!",size=28)
box(im,680,210,560,330,fill=LIGHT,title="A · Agent 实战录屏",items=["先开录屏，再让 Agent 进对局","每个节点汇报：进房 / 结束 / 已保存","核验文件，裁掉观战外框"],size=28)
box(im,1300,210,560,330,fill=(255,236,200),title="B · 引擎演绎渲染",tcol=ORA,items=["只选 seed、只写输入，不改规则","先试拍 1 个镜头，确认尺度","可重放验证，标注「实机画面演绎」"],size=28)
box(im,60,580,1100,440,fill=WHITE,title="镜头尺度规范（演绎默认值）",items=["放大约 1.8–2 倍，平滑跟随主角","主角约占画面高度 1/5–1/4","顶部 HUD 保留原尺寸；教学气泡、按键条只在副本里隐藏","抢先、被抢、差一点：必须有对手同框","高潮放在对局后段，风暴已收近"],bullet="✓",size=28)
box(im,1200,580,660,440,fill=(255,250,215),title="每个镜头交付",tcol=(150,110,0),items=["1080p60 MP4，前后各留 1 秒","3 张预览：开头 / 中段 / 结尾","输入磁带 JSON + 重放验证","关键时间点（卡歌词用）"],size=28)
footer(im); save(im,"footage-1")
print("footage done")
