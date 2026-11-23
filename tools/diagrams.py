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
SYM=set("✓✗→≤–")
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
("07","封面","pv-07-cover","后期","在信息流里，让人愿意点进来",
 ["成片","对标作品"],
 ["挑 5–10 个候选帧","封面讲故事，标题讲玩法","角色大、表情清楚","缩成小图和对标并排比"],
 ["各平台封面"],
 ["小图下标题看得清","封面与标题不重复","符合品牌色板","你确认"],
 [],None),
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
