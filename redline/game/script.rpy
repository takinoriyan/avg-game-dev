# 《红线》剧本 —— 由「场景拆解」「支线场景拆解」表自动生成
# 每行前的 #N 是原表全剧编号（支线为 支N-xxx），便于回查台词

## 每次启动进程时执行一次：重置标题海报为初始版本
## （从结局页「返回标题」走 MainMenu()，不会重跑本标签，仍显示对应结局海报）
label splashscreen:
    $ persistent.last_ending = None
    return

label start:
    jump ch01

label ch01:
    # 第1场 · 大学校园·白天
    scene bg image1 with fade
    show xiaoshuai s01 at ch_center with dissolve
    # 2
    "（OS）配合以下一组镜头：我叫小帅，"

    show xiaoshuai s14 at ch_center with dissolve
    # 3
    "但我一点都不帅，长相普通、家世普通、学历普通、工作……（叹气）也普通。"

    scene bg image2 with dissolve
    # 4
    "只有一样不普通，我有一个特异功能，"

    show nvshengjia s03 at ch_center with dissolve
    # 5
    "我能立刻在人群中找到能够成为我女朋友的人。"

    scene bg image1 with dissolve
    show xiaoshuai s01 at ch_center with dissolve
    # 6
    act "大学校园里，新生报到，熙熙攘攘的人群中，小帅在人群中一点都不起眼，路过的人撞到他，头都没有抬一下。"

    show xiaoshuai s04 at ch_left with dissolve
    show nvshengjia s03 at ch_right with dissolve
    # 7
    act "小帅一眼就看到了年轻的女孩甲，女孩甲的头上有一根红线，伸向小帅的方向。"

    show xiaoshuai s07 at ch_left with dissolve
    # 8

    act "女孩手里的行李箱忽然被对面走过的人撞倒了，小帅立刻上前一把扶住箱子。"

    show nvshengjia s01 at ch_right with dissolve
    # 9
    act "女孩甲看向小帅，露出甜美的微笑。"

    show xiaoshuai s02 at ch_left with dissolve
    # 10
    act "小帅也露出笑容。"

    jump ch02

label ch02:
    # 第2场 · 咖啡厅·白天
    scene bg image3 with fade
    show xiaoshuai s06 at ch_center with dissolve
    # 12
    "小帅（OS）配合以下一组镜头：我没有告诉过别人我的特异功能，因为说了她们也不信，而且，我只是能看到，却没有办法把喜欢的人留在身边。"

    # 13
    "那根只有我能看到的红线，为什么就不能一直缠绕在我爱的人的身上呢。"

    show xiaoshuai s15 at ch_center with dissolve
    # 14
    act "小帅坐在咖啡厅里，面前摆着两杯咖啡。"

    show xiaoshuai s15 at ch_left with dissolve
    show nvshengjia s02 at ch_right with dissolve
    # 15
    act "女生甲头上的红线明显断了，耷拉在女生的身后。"

    show xiaoshuai s06 at ch_left with dissolve
    # 16
    act "小帅看到女生甲头上断掉的红线，脸色变得灰白。"

    # 17
    act "女生坐下来，犹豫了以下开口。"

    show xiaoshuai s16 at ch_left with dissolve
    # 18
    nsj "我们……还是分开吧……"

    # 19

    act "小帅面前的咖啡倒了一杯，咖啡洒在桌子上。"

    jump ch03

label ch03:
    # 第3场 · 小帅卧室·夜晚
    scene bg image4 with fade
    show xiaoshuai s10 at ch_center with dissolve
    # 21
    "小帅（OS）配合以下镜头：28岁的我，第9次相亲，果然，又失败了。"

    # 22
    act "小帅一头栽倒在床上，一脸疲惫。"

    # 23
    act "一束玫瑰花被丢在床脚。"

    # 24
    act "手机页面显示已被删除好友，小帅赶紧拨打电话，对话里传来已成空号的提示音。"

    jump ch04

label ch04:
    # 第4场 · 街头斑马线边·白天
    scene bg image29 with fade
    # 26
    act "红灯迟迟不变绿。"

    show xiaoshuai s10 at ch_center with dissolve
    # 27
    act "小帅一脸生无可恋的看着对面的红灯。"

    menu:
        "……要怎么做？"
        "耐心被耗尽":
            jump side_4_1
        "红灯变绿，小帅走向马路对面":
            pass

    # 28
    act "良久红灯变绿，小帅一脸生无可恋的走向马路对面。"

    jump ch05

label ch05:
    # 第5场 · 咖啡厅·白天
    scene bg image3 with fade
    show xiaoshuai s17 at ch_left with dissolve
    show xiaomei s01 at ch_right with dissolve
    # 30
    act "小帅放下咖啡杯，对面坐着一个很漂亮的女人。"

    # 31
    xm "我叫小美，很高兴认识你。"

    show xiaoshuai s18 at ch_left with dissolve
    # 32
    act "小帅开心的看着小美，他的目光无法从小美头上的红线移开，小美头上的红线，似乎格外的粗壮结实一些。"

    show xiaoshuai s08 at ch_left with dissolve
    # 33
    xs "你对我，没有什么其他想问的吗？"

    show xiaomei s07 at ch_right with dissolve
    # 34
    xm "（思考）其他的，你刚刚已经都告诉我了呀。"

    # 35
    xm "想不到你的恋爱经历这么坎坷。"

    # 36
    act "小帅仍然不放心，小心翼翼的继续发问。"

    # 37
    xs "那你对另一半没有什么要求吗？"

    # 38
    xs "比如物质？"

    show xiaomei s03 at ch_right with dissolve
    # 39
    xm "（摇摇头）不过，有另外一个事情，你得答应我。"

    # 40
    xs "什么事？"

    # 41
    xm "就是我们约会的时候，我想带着我妹妹，她叫宁宁。"

    show xiaoshuai s03 at ch_left with dissolve
    # 42
    xs "呃......"

    show xiaomei s08 at ch_right with dissolve
    # 43
    xm "（赶紧补充）我知道这很难接受，所以你可以先考虑，没关系。"

    show xiaoshuai s19 at ch_left with dissolve
    # 44

    xs "我答应你。"

    show xiaomei s01 at ch_right with dissolve
    # 45
    xm "（笑得很开心）真的吗，我还以为你会拒绝。"

    # 46
    xm "你不问问为什么吗？"

    show xiaoshuai s08 at ch_left with dissolve
    # 47
    xs "为什么？"

    show xiaomei s02 at ch_right with dissolve
    # 48
    xm "因为我们的父母很早就不在了，我和妹妹共同继承了遗产，一直相依为命住在一起，不分你我，说好了永远都不分开。"

    show xiaoshuai s19 at ch_left with dissolve
    # 49
    xs "好，我答应你。"

    # 50
    xm "（掏出一张照片）这就是我的妹妹宁宁，"

    show xiaoshuai s20 at ch_left with dissolve
    # 51
    xm "其实她也来了......"

    # 52
    act "照片上是一个十分丑陋的女孩，眼中毫无希望，只有一片沉寂。"

    show xiaomei s07 at ch_right with dissolve
    # 53
    xm "你怎么了？"

    show xiaoshuai s03 at ch_left with dissolve
    # 54
    xs "没，没什么，"

    # 55
    xs "我只是觉得你真的很善良，你们俩的感情一定很好。"

    show xiaoshuai s08 at ch_left with dissolve
    # 56
    act "小美向门外招了招手，门外有人在拉门把手，小帅看到了一只同样难看且粗糙的手，皱起了眉头。"

    show xiaoshuai s20 at ch_left with dissolve
    # 57
    act "小帅回头看向小美，他惊讶而又惶恐的发现，小美头上的红线忽然断了。"

    show xiaoshuai s21 at ch_left with dissolve
    # 58
    act "小帅一脸绝望的看着小美。"

    show xiaomei s10 at ch_right with dissolve
    # 59
    act "小美却莞尔一笑。"

    # 60
    xm "时间还早，咱们要不要一起去看场电影。"


    show xiaoshuai s08 at ch_left with dissolve
    # 61
    act "小帅脸上浮现困惑的表情。"

    jump ch06

label ch06:
    # 第6场 · 电影院·夜晚
    scene bg image5 with fade
    show xiaoshuai s17 at ch_left with dissolve
    show xiaomei s01 at ch_right with dissolve
    # 63
    act "小帅和小美在电影院看恐怖电影，小美头上的红线又出现了。"

    show xiaomei s01 at ch_center with dissolve
    show ningning s01 at ch_right with dissolve
    # 64
    act "宁宁也来了，坐在小美旁边。"

    show xiaomei s12 at ch_center with dissolve
    # 65
    act "受到惊吓的小美吓得拉紧了宁宁的手，身子也侧向宁宁那边。"

    # 66
    act "小美头上的红线又消失了。"

    show xiaoshuai s08 at ch_left with dissolve
    show ningning s02 at ch_right with dissolve
    # 67
    act "小帅埋怨又不解地看着宁宁，宁宁仿佛在嘲笑他，在阴森的音乐映衬下，宁宁好像荧幕中走出来似的，显得更可怕了。"

    jump ch07

label ch07:
    # 第7场 · 餐厅·夜晚
    scene bg image6 with fade
    show xiaoshuai s03 at ch_left with dissolve
    show xiaomei s02 at ch_center with dissolve
    show ningning s01 at ch_right with dissolve
    # 69
    act "烛光晚餐，小帅坐在小美对面，尽量不去看她身边的宁宁。"

    show xiaoshuai s18 at ch_left with dissolve
    # 70
    act "小帅给小美夹菜，而小美一直不住地给宁宁的盘子里夹菜。"

    show xiaoshuai s10 at ch_left with dissolve
    # 71
    act "小帅接到一条短信，手机显示是房东发来的催收短信："

    # 72
    landlord "给你三天时间，再不交房租的话立马滚蛋！"

    # 73
    act "小帅查了一下余额，很无奈，只剩三位数了。"

    # 74
    xm "菜都凉了，快吃啊。"

    # 75
    act "小帅思绪还在房租上，一直听着手机屏幕，没有听见。"

    show xiaomei s07 at ch_center with dissolve
    # 76
    xm "看什么呢？"

    # 77
    xm "谁的信息？"

    show xiaoshuai s03 at ch_left with dissolve
    # 78
    act "小帅这才回过神，放下手机，急忙掩饰。"

    # 79
    xs "没，没谁，垃圾短信而已。"

    show xiaomei s02 at ch_center with dissolve
    # 80
    act "小美瞥见小帅的手机，手机还未所屏，小美没有表现出异样，不动声色地吃了一口菜。"

    # 81
    xm "亲爱的，你搬过来和我们一起住吧。"

    # 82
    act "小帅以为小美看到了什么，想遮住手机，此时手机已锁屏，小帅松了口气。"

    # 83
    xm "我们两个人住那么大的房子，太孤单了。"

    show xiaoshuai s08 at ch_left with dissolve
    # 84
    act "小帅放下筷子，看向宁宁，宁宁面无表情地盯着他。"

    show xiaomei s07 at ch_center with dissolve
    # 85
    xm "怎么了，你不愿意吗？"

    show xiaoshuai s03 at ch_left with dissolve
    # 86

    xs "没有，我当然愿意了。"

    show xiaomei s01 at ch_center with dissolve
    # 87
    xm "你看宁宁都同意了，她很高兴呢。"

    jump ch08

label ch08:
    # 第8场 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s22 at ch_left with dissolve
    show xiaomei s11 at ch_right with dissolve
    # 89
    act "夜里，小美在小帅的怀里熟睡，小帅轻轻亲吻了小美的脸，不想把她吵醒。"

    show xiaoshuai s23 at ch_left with dissolve
    # 90
    act "小帅抽出手臂，想点一根烟，没有摸到打火机。"

    show xiaomei s11 at ch_center with dissolve
    hide xiaoshuai with dissolve
    # 91
    act "小帅拉开门走了出去。"

    jump ch09

label ch09:
    # 第9场 · 小美家客厅·夜晚
    scene bg image8 with fade
    show ningning s11 at ch_center with dissolve
    # 93
    act "宁宁正坐在小美卧室门口的沙发上，一声不响地织毛衣。"

    # 94
    act "宁宁手里是红色的毛线，已经织出来的毛衣也是鲜艳的红色，没有其他的颜色。"

    show xiaoshuai s24 at ch_left with dissolve
    show ningning s11 at ch_right with dissolve
    # 95
    act "小帅迟疑了一下，从冰箱里拿出两罐啤酒，打开拉环放在宁宁面前。"

    # 96
    xs "还没睡？"

    # 97
    nn "（头也不抬，继续织毛衣）早点织完，她喜欢。"

    show ningning s16 at ch_right with dissolve
    # 98
    act "宁宁的声音有些沙哑，有点渗人。"

    # 99
    xs "你......"

    # 100
    nn "吓着你了吧。"

    # 101
    nn "听说太久没开口，声带会退化。"

    # 102
    xs "不、不是，你俩......感情真好。"

    show ningning s03 at ch_right with dissolve
    # 103
    nn "感情好？"

    # 104
    nn "或许是吧，我也不知道。"

    # 105
    act "昏暗的灯光把影子映在地上。"

    # 106
    nn "你看地上的影子，我就像是姐姐影子里的那个人，永远走不出来。"

    show xiaoshuai s23 at ch_left with dissolve
    # 107
    xs "为什么？"

    # 108
    nn "我的出生从来没有带来过欢乐，我甚至连名字都没有。"

    # 109
    nn "从我记事起，别人都叫我阿丑，宁宁这个名字是我自己改的。"

    # 110
    nn "不过无所谓了，没人会在意我叫什么。"

    # 111
    nn "就算改了名字，我也依然在姐姐的阴影里。"

    show xiaoshuai s25 at ch_left with dissolve
    # 112
    xs "是你自己不愿意走出去。"

    show ningning s04 at ch_right with dissolve
    # 113
    nn "没错，我就是不愿意。"

    # 114
    nn "你说我怨她吗，怨。"

    # 115
    nn "爱她吗，爱。"

    # 116
    nn "与其说我走不出去，不如说我更是寄生。"

    # 117
    nn "除了她，会有人接受我吗？"

    # 118
    xs "会的。"

    # 119
    xs "任何人在世界上都会有另一个适合她的人。"

    # 120
    xs "不是所有男人都看外表，心地善良的姑娘，也会有男人爱的。"

    # 121
    act "这话似乎刺痛了宁宁，她织毛衣的手突然停下了，眼神凌厉地盯着小帅。"

    # 122
    nn "那你呢？"

    # 123
    nn "你会不看外表吗？"

    # 124
    nn "会接受一个丑陋但善良的姑娘吗？"


    show xiaoshuai s24 at ch_left with dissolve
    # 125
    act "小帅迟疑了。"

    show xiaoshuai s26 at ch_left with dissolve
    # 126
    act "他以为是自己眼花了，他分明看到宁宁的头上出现了一根细细的红线，好像是要指向他的。"

    show xiaoshuai s23 at ch_left with dissolve
    # 127
    act "小帅没说话，使劲揉了揉眼睛。"

    show ningning s16 at ch_right with dissolve
    # 128
    nn "（嘲笑）你只是自欺欺人罢了，男人都一个样子。"

    # 129
    act "宁宁头上的红线又消失了。"

    show xiaoshuai s24 at ch_left with dissolve
    # 130
    xs "你误会了。"

    show xiaoshuai s23 at ch_left with dissolve
    # 131
    act "小帅怀疑自己喝多了，他放下啤酒，想去睡觉了。"

    show ningning s05 at ch_right with dissolve
    # 132
    nn "站住！"

    # 133
    nn "你那么积极地想让我走出去，该不会是想独占她吧？"

    show xiaoshuai s05 at ch_left with dissolve
    # 134
    act "宁宁一点点逼近小帅，小帅后退，慌乱之中打翻了啤酒。"

    show xiaoshuai s24 at ch_left with dissolve
    # 135
    xs "不，不是，你误会了。"

    # 136
    nn "你、休、想！"

    show ningning s17 at ch_right with dissolve
    # 137
    xm "你们怎么了？"

    # 138
    xm "在吵架吗？"

    show xiaomei s16 at ch_center with dissolve
    # 139
    act "小帅转身看见小美站在卧室门口，睡眼惺忪地望着两人。"

    # 140
    xs "（掩饰）没有，我们在聊天呢，声音有点大，吵醒你了？"

    show xiaoshuai s22 at ch_left with dissolve
    show xiaomei s17 at ch_center with dissolve
    # 141
    act "小美点点头，小帅搂着小美把她往卧室里带。"

    # 142
    xs "那我哄你睡，走吧走吧。"

    show xiaomei s18 at ch_center with dissolve
    # 143
    xm "（还想回头）那你们......"

    show xiaoshuai s24 at ch_left with dissolve
    # 144
    xs "聊完了，聊完了。"

    # 145
    xs "早点睡吧。"

    jump ch10

label ch10:
    # 第10场 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s23 at ch_left with dissolve
    show xiaomei s17 at ch_right with dissolve
    # 147
    act "小美依偎在小帅怀里，小帅心事重重的样子。"

    show xiaomei s16 at ch_right with dissolve
    # 148
    xm "你和宁宁在聊什么啊？"

    show xiaoshuai s24 at ch_left with dissolve
    # 149
    xs "没，没什么啊。"

    show xiaomei s06 at ch_right with dissolve
    # 150
    xm "（有点生气）真的？"

    # 151
    xm "那你慌什么。"

    show xiaoshuai s27 at ch_left with dissolve
    # 152
    xs "真的没什么，就聊了聊你们之前的生活，说你俩感情很好。"

    show xiaoshuai s23 at ch_left with dissolve
    # 153
    act "小帅说着，又看了看小美头上的红线。"

    show xiaomei s19 at ch_right with dissolve
    # 154
    xm "那当然了，我们一直形影不离的，你该不会吃醋了吧？"

    show xiaoshuai s22 at ch_left with dissolve
    # 155
    xs "我吃什么醋啊，我也把她当妹妹一样，有个妹妹在身边有什么的。"

    # 156
    xs "不过......（循循善诱）如果以后我们有了宝宝，他的想法我们也得考虑考虑，咱们仨整天形影不离，他的同学会怎么看他。"

    show xiaomei s17 at ch_right with dissolve
    # 157
    xm "能怎么看，我的妹妹，就是小姨啊。"

    # 158
    xs "那......如果宁宁永远嫁不出去，等咱们老了，还得多个要养老的人，咱孩子得多大负担啊。"

    # 159
    xm "你担心这个啊，钱的问题你不用担心，爸妈留给我们的足够。"

    show xiaoshuai s23 at ch_left with dissolve
    # 160
    xs "那我是没什么问题了，"

    # 161
    xs "对了，你问过宁宁的意见吗，她也愿意吗。"

    show xiaomei s16 at ch_right with dissolve
    # 162
    xm "什么意思？"

    # 163
    xm "她怎么会不愿意。"

    show xiaoshuai s25 at ch_left with dissolve
    # 164
    xs "你觉得这样对她真的好吗？"

    # 165
    xs "她一直在你身边，就会一直活在和你的对比中，她看到你这么幸福，想想自己不会觉得失落吗。"


    show xiaomei s04 at ch_right with dissolve
    # 166
    act "小美顿了一下，突然坐起身。"

    # 167
    xm "是她跟你说的？"

    # 168
    xm "她想离开？"

    show xiaoshuai s24 at ch_left with dissolve
    # 169
    xs "没有，没有，我是觉得为了宁宁好，应该给她一个自由的天地，追寻自己的幸福。"

    show xiaomei s18 at ch_right with dissolve
    # 170
    xm "可是......"

    # 171
    act "小美欲言又止，表情复杂，望着门的方向。"

    show xiaoshuai s11 at ch_left with dissolve
    # 172
    act "小帅看见门开着一条缝，屋外的一缕光照射，似乎有人站在门口。"

    show xiaomei s18 at ch_center with dissolve
    show ningning s17 at ch_right with dissolve
    # 173
    act "小帅起身，走到门口正要关门，宁宁果然就站在阴影里。"

    show ningning s16 at ch_right with dissolve
    # 174
    nn "我都听到了，果然让我猜中了。"

    show xiaoshuai s24 at ch_left with dissolve
    # 175
    act "小帅假装没听到，准备关门。"

    show ningning s05 at ch_right with dissolve
    # 176
    nn "我警告你，不要试图分开我们，否则你更没有好果子吃。"

    # 177
    act "宁宁拿着手里织毛衣的针指着小帅，恶狠狠的。"

    show xiaoshuai s05 at ch_left with dissolve
    show xiaomei s18 at ch_right with dissolve
    hide ningning with dissolve
    # 178
    act "小帅打了个寒颤，关上了门。"

    jump ch11

label ch11:
    # 第11场 · 浴室·夜晚
    scene bg image9 with fade
    show xiaoshuai s05 at ch_center with dissolve
    # 180
    act "小帅不断用冷水洗着脸，想让自己平静下来。"

    # 181
    act "宁宁的警告不断在他脑海里回荡。"

    show xiaoshuai s25 at ch_center with dissolve
    # 182
    act "小帅坐在马桶上思考，突然抬起头，似乎在做什么决定。"

    jump ch12

label ch12:
    # 第12场 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s23 at ch_center with dissolve
    # 184
    act "小帅走出浴室，床上却空无一人，小美不见了。"

    # 185
    xs "亲爱的？"

    show xiaoshuai s05 at ch_center with dissolve
    # 186
    act "无人回应，小帅有点慌，快步走出卧室寻找小美。"

    jump ch13

label ch13:
    # 第13场 · 露台·夜晚
    scene bg image10 with fade
    show xiaoshuai s23 at ch_left with dissolve
    show xiaomei s17 at ch_center with dissolve
    show ningning s17 at ch_right with dissolve
    # 188
    act "小帅闯进露台的时候，小美正和宁宁一起聊天。"

    # 189
    act "月亮很圆，夜空中星星点点的光洒在两人身上。"

    show ningning s08 at ch_right with dissolve
    # 190
    nn "今夜的星空真美。"

    # 191
    xm "以前我们也是这样一起看星星。"

    show ningning s03 at ch_right with dissolve
    # 192
    nn "自从他来了，就少了。"

    show xiaomei s05 at ch_center with dissolve
    # 193
    xm "对不起......"

    show ningning s17 at ch_right with dissolve
    # 194
    nn "（望向远处）还记得那座山吗？"

    show xiaomei s16 at ch_center with dissolve
    # 195
    xm "（顺着目光望去，疑问）山？"

    # 196
    xm "什么山？"

    show ningning s03 at ch_right with dissolve
    # 197
    act "宁宁的脸色突然有些难看。"

    # 198
    nn "没什么，只是听说山上的景很美。"

    show xiaomei s19 at ch_center with dissolve
    # 199
    xm "那有空我们一起去看看。"

    # 200
    act "突然，宁宁手里的毛衣掉下去了，挂在阳台的铁丝上。"

    show xiaomei s04 at ch_center with dissolve
    # 201
    xm "呀，怎么那么不小心。"

    # 202
    act "小美说着，就伸手去捡毛衣。"


    show xiaoshuai s05 at ch_left with dissolve
    # 203
    act "小美的身体已经探出阳台大半截，小帅赶快跑过去，把小美抓回了阳台。"

    # 204
    xs "你在干嘛？"

    show xiaomei s19 at ch_center with dissolve
    # 205
    xm "捡毛衣啊，亲爱的，你紧张的样子太可爱了。"

    # 206
    xs "太危险了！"

    # 207
    xm "放心，我有分寸的。"

    # 208
    xm "（扬了扬手里的毛衣）你看我这不是够到了吗，而且宁宁就在旁边，会保护我的。"

    # 209
    act "小帅心有余悸地看了看宁宁。"

    show ningning s16 at ch_right with dissolve
    # 210
    act "宁宁却是站在远处，盯着小帅，露出轻蔑地笑容。"

    jump ch14

label ch14:
    # 第14场 · 山脚游乐场·白天
    scene bg image11 with fade
    show xiaoshuai s28 at ch_left with dissolve
    show xiaomei s20 at ch_center with dissolve
    show ningning s18 at ch_right with dissolve
    # 212
    act "小帅、小美和宁宁来到游乐场里玩，游乐场建在山脚下。"

    # 213
    xm "这儿真美，我们一起拍张照吧。"

    show xiaoshuai s29 at ch_left with dissolve
    # 214
    act "小帅把相机递给路过的人。"

    # 215
    xs "不好意思，请问能帮我们拍个照片吗？"

    # 216
    act "路人点头接过相机。"

    show xiaoshuai s30 at ch_left with dissolve
    show ningning s12 at ch_right with dissolve
    # 217
    act "小帅和小美摆好姿势站好，宁宁却站在一边，没有过来。"

    # 218
    xm "宁宁，快来。"

    # 219
    act "宁宁摆摆手，不肯过来。"

    show xiaomei s21 at ch_center with dissolve
    # 220
    xm "快来，我们一家人，一起留个念。"

    # 221
    nn "（犹豫）你们拍吧。"

    # 222
    act "小美跑过去拉着宁宁，留小帅自己在那站着，路人举着相机也等在一边。"

    # 223
    act "宁宁被小美拉了过来，扭扭捏捏地，慢慢地才走进镜头。"

    show xiaomei s20 at ch_center with dissolve
    show ningning s18 at ch_right with dissolve
    # 224
    act "“咔嚓”一声，三个人被框进了照相机，小美笑得很开心，宁宁却面无表情，他们的背后是一座大山。"

    show xiaoshuai s29 at ch_left with dissolve
    # 225
    act "小帅从路人手里接过相机，不好意思地笑着。"

    # 226
    xs "不好意思，麻烦你了，谢谢，谢谢。"

    jump ch15

label ch15:
    # 第15场 · 缆车·白天
    scene bg image12 with fade
    show xiaoshuai s28 at ch_left with dissolve
    show xiaomei s20 at ch_center with dissolve
    show ningning s18 at ch_right with dissolve
    # 228

    act "三个人排着队等缆车，当缆车到达他们面前的时候，"

    menu:
        "……要怎么做？"
        "小帅拉起小美，小美刻意往后闪了一下给宁宁让出道":
            jump side_15_1
        "小帅拉小美进车，将宁宁留在外面":
            pass

    show xiaoshuai s31 at ch_left with dissolve
    # 229
    act "小帅拉起小美冲进了包厢，然后关了门，把宁宁丢在了外面。"

    show ningning s19 at ch_right with dissolve
    # 230
    act "缆车在移动，宁宁暴怒了，可是缆车还是离她越来越远。"

    show xiaomei s22 at ch_right with dissolve
    hide ningning with dissolve
    # 231
    act "缆车里的小美也慌了，嘴里叫着宁宁。"

    show xiaoshuai s32 at ch_left with dissolve
    show xiaomei s13 at ch_right with dissolve
    # 232
    act "当缆车到达山腰，小美突然沉默了，紧接着就晕倒失去了意识。"

    # 233
    xs "小美，你怎么了？"

    # 234
    xs "醒醒啊！"

    # 235
    act "小帅慌张地检查着小美的鼻息，用了掐人中等各种办法，小美还是没有醒过来，小帅赶紧掏出手机拨打了120。"

    jump ch16

label ch16:
    # 第16场 · 城市街景·白天
    scene bg image13 with fade
    # 237
    act "急促的警报声，一辆救护车疾驰在城市公路上。"

    jump ch17

label ch17:
    # 第17场 · 医院走廊·白天
    scene bg image14 with fade
    show xiaomei s13 at ch_center with dissolve
    # 239
    act "小美被推进了急救室。"

    show xiaoshuai s32 at ch_left with dissolve
    show ningning s19 at ch_right with dissolve
    hide xiaomei with dissolve
    # 240
    act "小帅等在走廊上，宁宁恶狠狠地盯着他。"

    # 241
    nn "我警告过你，不要试图分开我们，是你害了她！"

    show xiaoshuai s33 at ch_left with dissolve
    # 242
    xs "对不起，是我的错，以后再也不会了，我发誓。"

    show xiaoshuai s33 at ch_center with dissolve
    hide ningning with dissolve
    # 243
    act "宁宁走进急救室。"

    scene bg image15 with dissolve
    show xiaomei s13 at ch_center with dissolve
    # 244
    act "小美被抢救了过来，心电监测仪发出的声音逐渐平稳。"

    scene bg image14 with dissolve
    show xiaoshuai s34 at ch_left with dissolve
    show yisheng s01 at ch_right with dissolve
    # 245
    xs "医生，她怎么样了？"

    # 246
    ys "医  生：已经没事了，可能是情绪刺激导致的昏厥，回去多注意休息，保持情绪稳定。"

    show xiaoshuai s28 at ch_left with dissolve
    # 247
    act "小帅松了口气。"

    jump ch18

label ch18:
    # 第18场 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s22 at ch_left with dissolve
    show xiaomei s11 at ch_right with dissolve
    # 249
    act "小帅看着熟睡的小美，轻轻抚摸着小美的头发。"

    show xiaoshuai s11 at ch_left with dissolve
    # 250
    act "小帅忽然发现小美后脑勺的发丝上有一根很细的红线，起初他以为是头发，想帮她顺好，细看发现这根线很长，一直延伸到屋外。"

    show xiaoshuai s11 at ch_center with dissolve
    hide xiaomei with dissolve
    # 251
    act "小帅拉着那根细线，朝着线延伸的方向走出房门。"

    jump ch19

label ch19:
    # 第19场 · 宁宁卧室·夜晚
    scene bg image16 with fade
    # 253
    act "细线一直延伸到宁宁的卧室里。"

    call yiyi_segment  # 翌日・夜路玩法段：结束后自动回到主线

    show xiaoshuai s11 at ch_center with dissolve
    # 254
    act "小帅走进宁宁的房间，房间的墙壁上贴满了照片，都是用拍立得拍下来的。"

    # 255
    act "小帅驻足，发现这些照片都是姐妹俩的合影，此外还有他们三个人的合影。"

    # 256
    act "宁宁的声音在身后幽幽地响起。"

    # 257
    nn "你来干什么？"

    show xiaoshuai s26 at ch_left with dissolve
    show ningning s16 at ch_right with dissolve
    # 258
    act "小帅转过身，宁宁看到了他手里攥着的红线，小帅也看到线的另一端竟然在宁宁手上，愣住。"

    # 259
    nn "果然，还是被你发现了。"


    # 260
    xs "这是什么？"

    # 261
    nn "如你所见。"

    show xiaoshuai s09 at ch_left with dissolve
    # 262
    xs "（大声）这是什么？"

    # 263
    xs "你对小美做了什么？"

    show ningning s17 at ch_right with dissolve
    # 264
    nn "早晚会被发现的，那我现在就告诉你。"

    # 265
    xs "是你伤害了小美！"

    show ningning s16 at ch_right with dissolve
    # 266
    nn "我怎么会伤害我自己呢？"

    show xiaoshuai s23 at ch_left with dissolve
    # 267
    xs "你在说什么？"

    show ningning s04 at ch_right with dissolve
    # 268
    nn "是的，我就是小美，小美就是我，小美就只是一个皮囊，一切都是我。"

    show xiaoshuai s09 at ch_left with dissolve
    # 269
    xs "你疯了！"

    # 270
    nn "其实小美根本就不存在，或者说，曾经存在，可是她早就死了！"

    show xiaoshuai s26 at ch_left with dissolve
    # 271
    xs "你胡说......"

    show ningning s05 at ch_right with dissolve
    # 272
    nn "你真的以为以你的条件，真正的小美会答应你吗？"

    # 273
    nn "那时候，她是校花，多少男人都为她疯狂，可她全都拒绝了。"

    # 274
    nn "因为那些男人都是肤浅的，只看外表而不在意她的内心。"

    # 275
    nn "但你也只是个看外表的人！"

    show xiaoshuai s23 at ch_left with dissolve
    # 276
    xs "（喃喃地）不可能......"

    show ningning s03 at ch_right with dissolve
    # 277
    act "宁宁看了小帅一眼，脸上露出了悲伤。"

    # 278
    nn "还记得姐姐跟我讲过，我也会遇到喜欢我的男人，这个人一定是重视内心的好男人，她让我等，因为值得。"

    # 279
    nn "可是我没想到，那个男人真的出现的时候，我原本的期待和欣喜，彻底毁掉了我们的生活。"

    jump ch20

label ch20:
    # 第20场 · 郊外山路·白天·回忆
    scene bg image17 with fade
    show xiaomei s23 at ch_left with dissolve
    show ningning s20 at ch_right with dissolve
    # 281
    act "小美、宁宁姐妹俩在前面骑着自行车，有说有笑。"

    # 282
    nn "这山上的景色真美。"

    # 283
    xm "我看呐是你心里更美，看把你乐的。"

    # 284
    xm "我就说吧，你的他肯定会出现的。"

    show ningning s21 at ch_right with dissolve
    # 285
    nn "可我还是有点担心，他是真的喜欢我吗？"

    # 286
    nn "我有什么值得他喜欢的呢？"

    show xiaomei s24 at ch_left with dissolve
    # 287
    xm "那这样，你先躲起来，等会他来了，我帮你考验他一下。"

    show nanren s01 at ch_left with dissolve
    show xiaomei s24 at ch_center with dissolve
    # 288
    act "宁宁买水回来，看见那个男人和小美的背影，小美坐在一块石头上，假装受伤了，两人正在交谈。"

    show ningning s22 at ch_right with dissolve
    # 289
    act "宁宁躲在一棵大树后悄悄听着两人的对话。"

    # 290
    nr "男  人：好吧，我承认，其实我喜欢的是你。"

    # 291
    nr "我靠近宁宁，其实就是为了离你近一点。"

    show xiaomei s25 at ch_center with dissolve
    # 292
    xm "你怎么能这么做！"

    # 293
    xm "你不知道宁宁对你的感情吗？"

    # 294
    nr "男  人：你的爱慕者太多了，我没有别的办法，其实我也不想伤害她。"

    # 295
    xm "你这个混蛋，你这样做简直无耻！"

    show ningning s09 at ch_right with dissolve
    # 296
    act "宁宁手里的水瓶掉在地上，眼泪夺眶而出。"

    show xiaomei s26 at ch_left with dissolve
    hide nanren with dissolve
    # 297
    act "宁宁站起来，跨上自行车飞快地骑走了，身后传来小美焦急的呼喊。"

    # 298
    xm "宁宁！"

    # 299
    xm "你等等！"

    # 300
    xm "宁宁！"

    # 301
    act "宁宁在前面骑着，眼泪流下来，却丝毫没有放慢速度。"

    # 302
    nn "都是骗子，骗子。"

    # 303
    nn "我早该想到的，从小到大都没人喜欢我，我怎么会有这种奢求呢？"

    # 304
    nn "我真蠢。"

    # 305
    xm "不是的，不是......"

    show xiaomei s27 at ch_left with dissolve
    # 306
    act "宁宁哭的很伤心，小美也哭了，眼泪模糊了双眼。"

    show xiaomei s15 at ch_left with dissolve
    # 307
    act "小美在后面焦急地追宁宁，突然，小美一声尖叫，连车带人冲出了道路，摔下去了。"

    # 308
    act "宁宁急忙来到小美身边，看到小美倒在血泊中。"

    # 309
    nn "（哭着）姐，姐，你别吓我，我错了。"

    # 310
    act "宁宁抓着小美的手，试探她的鼻息。"

    jump ch21

label ch21:
    # 第21场 · 救护车内·白天·回忆
    scene bg image18 with fade
    show xiaomei s15 at ch_left with dissolve
    show ningning s09 at ch_right with dissolve
    # 312
    act "救护车赶来把小美抬了上去，宁宁也跟着上了车，她一直紧紧握着小美的手。"

    jump ch22

label ch22:
    # 第22场 · 抢救室门外·白天
    scene bg image28 with fade
    show yisheng s03 at ch_left with dissolve
    show ningning s13 at ch_right with dissolve
    # 314
    act "宁宁焦急地等在抢救室外，抢救中的灯光熄灭，医生走了出来。"

    # 315
    nn "医生，我姐姐怎么样了？"

    # 316
    ys "医  生：（摇摇头）对不起，太迟了。"

    # 317
    ys "请节哀。"

    scene bg image15 with dissolve
    show yisheng s03 at ch_left with dissolve
    show ningning s09 at ch_right with dissolve
    # 318
    act "宁宁崩溃了，一边哭一边跑向小美的病床。"

    # 319
    nn "不可能，她还活着，明明还活着啊。"

    show xiaomei s15 at ch_center with dissolve
    # 320
    act "小美平静的躺着，心电监测仪已然是一条直线。"

    show xiaomei s15 at ch_left with dissolve
    hide yisheng with dissolve
    # 321
    act "医生叹了口气，和其他人一起离开。"

    # 322
    act "一片死寂，只有宁宁的哭声。"

    # 323
    act "宁宁紧紧握住了小美的手，小美却突然睁开了眼睛。"

    hide ningning with dissolve
    hide xiaomei with dissolve
    # 324
    act "【回忆完】"

    jump ch23

label ch23:
    # 第23场 · 宁宁卧室·夜晚
    scene bg image16 with fade
    show xiaoshuai s23 at ch_left with dissolve
    show ningning s03 at ch_right with dissolve
    # 326
    act "宁宁沉浸在回忆中。"

    # 327
    nn "我知道姐姐已经死了，可是我发现，只要我握着她的手，或者一个链接物，哪怕是一根线，我竟然可以通过她的眼睛去看，去感受。"

    # 328
    nn "她变成了一个可供给我支配的躯壳，这就是她对我的补偿吧，不，是命运的安排！"

    show ningning s06 at ch_right with dissolve
    # 329
    act "宁宁几乎有点疯狂，有些凄惨地笑着。"

    # 330
    nn "没想到吧，你谈了这么久的恋爱，其实对象一直是我。"

    show xiaoshuai s26 at ch_left with dissolve
    # 331
    xs "这不是真的......"

    show xiaoshuai s11 at ch_left with dissolve
    # 332
    act "小帅死死盯着宁宁。"

    # 333
    act "宁宁的头上果然生出了指向小帅的结结实实的红线。"

    # 334
    nn "怎么了？"

    # 335
    nn "怕了吗？"

    # 336
    nn "你不是我们遇到的第一个男人了，之前那些人知道真相后，就消失的无影无踪，说好永远在一起的，男人，果然都是骗子。"

    # 337
    nn "（逼近小帅）你怎么不害怕啊？"

    # 338
    nn "呵，我等的就是今天，看你们受到刺激落荒而逃的下场！"

    show xiaoshuai s25 at ch_left with dissolve
    # 339
    act "小帅突然站起身，没有逃，而是紧紧抓住宁宁的肩膀。"

    # 340
    xs "这不是真相！"

    # 341
    xs "这根线是可以扯断的。"

    show ningning s04 at ch_right with dissolve
    # 342
    nn "是吗？"

    # 343
    nn "那你敢吗？"

    # 344
    nn "扯断了线，小美就真的完了，她的躯壳会消失、会腐烂，这回我不会再去救她了，这个游戏我玩够了。"


    # 345
    act "小帅突然扯断了那根宁宁手里的细红线。"

    show ningning s23 at ch_right with dissolve
    # 346
    act "看见线落了地，宁宁却有些慌了，她冲出了房间，小帅紧随其后。"

    jump ch24

label ch24:
    # 第24场 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s25 at ch_left with dissolve
    show ningning s23 at ch_right with dissolve
    # 348
    act "宁宁冲进小美的房间，床上却没有小美的身影，小美不见了。"

    # 349
    act "宁宁慌张地寻找小美的身体。"

    # 350
    nn "你把她的身体藏哪了？"

    show xiaoshuai s27 at ch_left with dissolve
    # 351
    xs "我没有藏任何东西。"

    show ningning s05 at ch_right with dissolve
    # 352
    nn "一定是你把她藏起来了！"

    # 353
    nn "快帮我找出来！"

    # 354
    xs "我真的没有。"

    show ningning s23 at ch_right with dissolve
    # 355
    nn "别开玩笑了！"

    # 356
    nn "如果躯壳都没有了，就更没可能复活了！"

    # 357
    nn "快点帮我找！"

    show xiaoshuai s25 at ch_left with dissolve
    # 358
    act "这时，小帅突然从背后拍了拍宁宁，宁宁转过身。"

    show ningning s24 at ch_right with dissolve
    # 359
    act "小帅正举着拍立得相机对准宁宁，宁宁连连后退几步，试图挡住自己。"

    # 360
    nn "不要！"

    # 361

    act "可是小帅还是抢先一步按下了快门。"

    # 362
    act "相纸缓缓从相机里出来了，小帅把照片递到宁宁面前，宁宁很抗拒。"

    # 363
    nn "我不要看......不好看！"

    show xiaoshuai s22 at ch_left with dissolve
    # 364
    xs "谁说不好看。"

    show ningning s07 at ch_right with dissolve
    # 365
    act "宁宁瞥到照片，突然愣住了，照片上的人分明是小美的脸。"

    # 366
    act "小帅拉着宁宁来到穿衣镜前，镜子里映出的人也是小美。"

    # 367
    xs "你有多久没有照过镜子了？"

    # 368
    xs "你好好看看，你是谁。"

    show xiaomei s14 at ch_right with dissolve
    hide ningning with dissolve
    # 369
    act "小美摸着自己的脸，一副不可置信的表情。"

    # 370
    xm "怎......怎么可能......"

    show xiaoshuai s25 at ch_left with dissolve
    # 371
    act "小帅看着小美，缓缓开口。"

    # 372
    xs "其实那根线根本就不存在，因为当年死去的人是宁宁。"

    jump ch25

label ch25:
    # 第25场 · 郊外山路·白天·回忆
    scene bg image17 with fade
    show ningning s09 at ch_center with dissolve
    # 374
    act "宁宁躲在树后，听到两人的对话。"

    show xiaomei s26 at ch_left with dissolve
    show ningning s09 at ch_right with dissolve
    # 375
    act "站起来，跨上自行车飞快地骑走了，身后传来小美焦急的呼喊。"

    # 376
    xm "宁宁！"

    # 377
    xm "你等等！"

    # 378
    xm "宁宁！"

    # 379
    act "宁宁在前面骑着，眼泪流下来，却丝毫没有放慢速度。"

    # 380
    act "泪水模糊了双眼，宁宁连人带车冲出道路，摔下山去。"

    show xiaomei s27 at ch_left with dissolve
    show ningning s15 at ch_right with dissolve
    # 381
    act "小美赶到，抱着宁宁的尸体，痛哭流涕。"

    # 382
    xm "都是我的错......如果不是这次考验......对不起，对不起......求求你，醒过来......"

    jump ch26

label ch26:
    # 第26场 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s25 at ch_left with dissolve
    show xiaomei s05 at ch_right with dissolve
    # 384
    act "小美泪流满面。"

    # 385
    xs "宁宁的死对你打击非常大，你认为她是带着对你的恨意离去的，这使你非常自责。"

    show xiaomei s04 at ch_right with dissolve
    # 386
    xm "不可能，宁宁怎么可能死了呢，我明明可以看见她。"

    # 387
    xs "那是你的幻想！"

    # 388
    xs "你骗自己说她可以利用你的身体活下去，你才能从愧疚中走出来。"

    show xiaomei s09 at ch_right with dissolve
    # 389
    xm "那不是幻象，我真的感觉到她的存在！"

    # 390
    xs "接受现实吧，是你一直在告诉自己，你们两个人共用一个身体，她的生命就会延续，而你也会得到些许的心安。"

    # 391
    xm "（崩溃）你骗我！"

    # 392
    xm "那么一个大活人，怎么就是假的呢？"

    show xiaoshuai s22 at ch_left with dissolve
    # 393
    act "小帅慢慢靠近小美，搂住她的肩膀，小美很抗拒。"

    # 394
    xs "不要怕，你只是病了。"

    # 395
    act "小美不住地摇头。"

    # 396
    xs "医生说你因为受到刺激所以产生了精神分裂。"

    show xiaomei s16 at ch_right with dissolve
    # 397
    xm "我去看过医生？"

    # 398
    act "小帅拿出原本宁宁一直在织的红色毛衣。"

    # 399
    xs "你看，这就是心理医生建议的，通过抚摸柔软的东西，来让你的心情平静。"

    show xiaomei s18 at ch_right with dissolve
    # 400
    xm "所以……我疯了么？"

    # 401
    xs "放心，医生说你可以是可以完全康复的。"

    # 402
    xs "其实前段时间，你已经平静了许多，我以为你已经好了，就带你去了出事的那座山，但是你在缆车上，看到了宁宁的死亡地点之后，再次受到了刺激，所以才会晕倒的。"

    show xiaoshuai s35 at ch_left with dissolve
    # 403
    xs "都怪我，太心急。"

    show xiaoshuai s27 at ch_left with dissolve
    # 404
    act "小帅从抽屉里翻出了病历单，里面还有医生手写的药剂单，还有治疗精神疾病的药物。"

    show xiaoshuai s22 at ch_left with dissolve
    # 405
    xs "你看，你一直有在治疗，放心，我会一直陪着你，照顾你，直到你完全好起来。"

    show xiaomei s16 at ch_right with dissolve
    # 406
    act "小美接过病历单，一些片段在她脑海里闪过。"

    jump ch27

label ch27:
    # 第27场 · 回忆蒙太奇
    scene bg image19 with fade
    scene bg image20 with dissolve
    show xiaoshuai s36 at ch_left with dissolve
    show xiaomei s28 at ch_center with dissolve
    show yisheng s04 at ch_right with dissolve
    # 408
    act "（镜头一）医院里，小美恐惧地望着周围陌生的一切，缩着身子坐在医生面前，小帅在她身边，正在跟医生交谈。"

    scene bg image24 with dissolve
    show xiaomei s29 at ch_center with dissolve
    # 409
    act "（镜头二）小美退还追求者送她的昂贵礼物，对方一脸不可置信和失落。"

    scene bg image25 with dissolve
    show xiaomei s30 at ch_left with dissolve
    show ningning s15 at ch_right with dissolve
    # 410
    act "（镜头三）救护车拉走了宁宁的尸体，小美绝望地哭喊，却没能阻止。"

    scene bg image26 with dissolve
    # 411
    act "（镜头四）宁宁的追悼仪式，人群中挤满了穿黑衣服的人，眼里尽是可惜和哀伤，是同学们来悼念宁宁，给她献花。"

    # 412
    act "角落里有一个身影，似乎就是小帅，却有点模糊。"

    scene bg image27 with dissolve
    show xiaomei s31 at ch_center with dissolve
    # 413
    act "（镜头五）小美走出殡仪馆，手上抱着宁宁的遗照，一枝花掉在地上，小美伸手去捡，有一只手却早她一步捡起了花。"

    show xiaomei s31 at ch_left with dissolve
    show ningning s25 at ch_right with dissolve
    # 414
    act "小美转身，看到了站在身后的宁宁。"

    show xiaomei s32 at ch_left with dissolve
    # 415
    xm "（激动地）我就知道你没有离开我。"

    # 416
    nn "我舍不得离开你，姐姐。"

    show xiaomei s31 at ch_left with dissolve
    # 417
    xm "对不起，你还恨我吗？"

    # 418
    xm "我还没有机会跟你解释......"

    # 419
    nn "我怎么会恨你呢，你是我姐姐啊。"

    # 420
    xm "你骑得太快了，我追不上你，我好后悔。"

    show ningning s26 at ch_right with dissolve
    # 421
    nn "（苦笑）一直以来都是我追随你，原来被你追是这种感觉。"

    # 422
    nn "也好，终于到摆脱你的阴影了。"

    # 423
    act "说着，宁宁转身，打算离去。"

    # 424
    act "小美一把抓住宁宁。"

    show xiaomei s33 at ch_left with dissolve
    # 425
    xm "你要去哪儿？"

    # 426
    nn "我要去见咱们的爸妈了，我想去问问她们，为什么，把我生的和你差距那么大。"

    show xiaomei s31 at ch_left with dissolve
    # 427
    xm "爸妈离开了我，你也要离开我吗。"

    # 428
    xm "别走......让我来弥补你吧，只要你不离开。"

    # 429
    act "小美死死拉住宁宁的手，不让她走。"

    show ningning s27 at ch_right with dissolve
    # 430
    act "宁宁转过身来。"

    # 431
    nn "哪怕和你共用一个身体？"

    show xiaomei s34 at ch_left with dissolve
    # 432
    xm "（坚定）哪怕你和我共用一个身体，以后我们再也不分开了。"

    jump ch28

label ch28:
    # 第28场 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s22 at ch_left with dissolve
    show xiaomei s05 at ch_right with dissolve
    # 434
    act "小帅拍着小美的背，温柔地安抚她。"

    # 435
    act "小美哭成了个泪人，小帅耐心地拿纸给她擦眼泪。"

    # 436
    xm "我好像......想起了一些事，原来，全都是我的错。"

    # 437
    xs "乖，不是你的错，别想太多。"

    # 438
    xm "是我太自我，忽略了她。"

    # 439
    xm "就连死后，我也把她强留在身边，逼着她原谅我，想象她原谅我，减轻我的罪过，我是不是太自私了。"

    # 440
    xs "不是，你只是太爱她了，不想失去她。"

    show xiaomei s35 at ch_right with dissolve
    # 441
    act "小美突然在坐直了身体，擦了擦眼泪，认真地看着小帅。"

    # 442
    xm "在我身边的人，都很辛苦吧，你也是。"

    # 443
    xs "我们都很幸福。"

    # 444
    act "小美拧开药瓶，里面就剩一粒了。"


    # 445
    act "小美吃了最后一粒药，小帅端了一杯温水递给她。"

    # 446
    xm "明天带我去看医生吧，我一定要好起来。"

    show xiaoshuai s12 at ch_left with dissolve
    # 447
    xs "（接过空瓶，带着复杂的神情）好。"

    jump ch29

label ch29:
    # 第29场 · 医生办公室·白天
    scene bg image20 with fade
    show xiaomei s28 at ch_left with dissolve
    show yisheng s04 at ch_right with dissolve
    # 449
    act "心理医生开好了药，小帅起身去交费，办公室里只剩下小美和医生两个人。"

    # 450
    xm "医生，我能好起来吗？"

    # 451
    ys "目前来看，你已经稳定了许多。"

    # 452
    ys "治病嘛，不能心急。"

    show xiaomei s36 at ch_left with dissolve
    # 453
    xm "我想快点好起来。"

    # 454
    ys "你只要每天按量服药，就不会看到幻象。"

    # 455
    ys "上次给你开的药，都吃完了吗？"

    # 456
    xm "昨天是最后一片。"

    show yisheng s02 at ch_right with dissolve
    # 457
    act "医生表情惊讶，他明显察觉到了问题。"

    # 458
    ys "你吃的太快了，每天只能吃一片，不要随便加量，容易引起肾脏负担。"

    show xiaomei s37 at ch_left with dissolve
    # 459
    xm "其实我不太记得每天吃过多少，都是我男朋友嘱咐我吃的。"

    show yisheng s04 at ch_right with dissolve
    # 460
    ys "你男朋友是个不错的人，对你真好。"

    # 461
    ys "上次你和幻象交流，差点掉下阳台，还好有他看着你。"

    # 462
    xm "我不记得这件事了，我精神状态不好的时候，经常健忘。"

    # 463
    xm "他可能是怕我负担太大，都没告诉我。"

    # 464
    ys "我见过太多病人，家人失去耐心，很可怜。"

    show xiaomei s36 at ch_left with dissolve
    # 465
    xm "我的病让他很辛苦，所以我一定要好起来。"

    show xiaoshuai s37 at ch_left with dissolve
    show xiaomei s38 at ch_center with dissolve
    # 466
    act "小帅交费回来，小美站起身，挽着小帅的胳膊。"

    # 467
    xs "谢谢医生，我们过段时间再来复查。"

    show yisheng s04 at ch_center with dissolve
    hide xiaomei with dissolve
    hide xiaoshuai with dissolve
    # 468
    act "小帅和小美离开了。"

    jump ch30

label ch30:
    # 第30场 · 医院门口·白天
    scene bg image21 with fade
    show xiaoshuai s38 at ch_left with dissolve
    show xiaomei s38 at ch_right with dissolve
    # 470
    act "小帅和小美走出医院，小帅摸了摸手机，发现没在身上。"

    # 471
    xs "我手机好像落在医生办公室了。"

    # 472
    xm "那我陪你回去取吧。"

    show xiaoshuai s37 at ch_left with dissolve
    # 473
    xs "不用，里面消毒水味太重，对你不好。"

    # 474
    xs "你去车里等我，别乱跑哦，我很快就回来。"

    show xiaoshuai s36 at ch_center with dissolve
    hide xiaomei with dissolve
    # 475
    act "小帅返身往院内走去。"

    jump ch31

label ch31:
    # 第31场 · 医生办公室·白天
    scene bg image20 with fade
    show xiaoshuai s36 at ch_left with dissolve
    show yisheng s04 at ch_right with dissolve
    # 477
    act "小帅敲了敲办公室的门，推门进来。"

    # 478
    ys "还有什么事吗？"

    show xiaoshuai s39 at ch_left with dissolve
    # 479
    xs "真不好意思，再耽误您一会儿。"

    # 480
    xs "刚才她在这里我没提，我想请您给我开点安眠药。"

    # 481
    ys "看得出来，你的心理压力也不小。"

    # 482
    ys "毕竟照顾一个精神病人很累，但是你也要注意自己的身体啊。"

    # 483
    ys "是睡不着吗？"

    show xiaoshuai s40 at ch_left with dissolve
    # 484
    xs "（点头）不瞒您说，我的确很累。"

    # 485
    xs "总是担心会出事，所以就更紧张地睡不着觉了。"

    # 486
    ys "其实，锁紧门窗，藏起锐利的东西，没必要太紧张的。"

    # 487
    xs "可能是我太紧张她了吧。"

    # 488
    xs "所以麻烦您，还是给我开点安眠药吧。"

    # 489
    act "医生看着小帅的黑眼圈，拿起笔，同意了给他开药。"

    # 490
    xs "谢谢医生。"

    show xiaoshuai s38 at ch_left with dissolve
    # 491
    xs "对了，这个药和刚才开的那些药，能一起吃吗？"

    show yisheng s05 at ch_right with dissolve
    # 492
    act "医生本来正在写字的手停了下来，他郑重的看着小帅。"

    # 493
    ys "你是说给你女朋友吃还是自己吃？"

    # 494
    ys "不是你要吃吗？"

    show xiaoshuai s39 at ch_left with dissolve
    # 495

    xs "嗯，对对，是我吃，我就是怕她也睡不好。"

    # 496
    act "医生皱了皱眉，继续写处方。"

    # 497
    ys "你女朋友只是精神状态不好，睡眠上问题不大，那就不要吃安眠药。"

    # 498
    ys "毕竟是药，我不建议一起吃。"

    # 499
    xs "好。"

    show xiaoshuai s41 at ch_left with dissolve
    # 500
    act "医生正在开药，小帅看着医生的办公桌，桌子下边突然伸出一只手来，像是要掐住小帅的脖子，小帅一脸恐慌。"

    jump ch32

label ch32:
    # 第32场 · 郊外山路·白天·回忆
    scene bg image17 with fade
    show xiaoshuai s42 at ch_center with dissolve
    # 502
    act "当年那个男人的背影渐渐清晰，是小帅。"

    show xiaoshuai s42 at ch_left with dissolve
    show xiaomei s24 at ch_right with dissolve
    # 503
    act "小帅推着自行车，只看见小美一个人坐在路边的石头上。"

    # 504
    xs "怎么就你一个人？"

    # 505
    xm "我的脚踝扭了，宁宁去帮我买药了。"

    show xiaoshuai s43 at ch_left with dissolve
    # 506
    xs "（着急地走上前）伤的怎么样？"

    # 507
    xs "严重吗？"

    # 508
    xm "还好，就是有点疼。"

    show xiaoshuai s44 at ch_left with dissolve
    # 509
    act "小帅在小美身边坐下，查看小美的伤势。"

    show xiaoshuai s45 at ch_left with dissolve
    # 510
    act "小美故意靠近小帅，小帅有点紧张。"

    # 511
    xm "我以前是不是见过你啊。"

    show xiaoshuai s46 at ch_left with dissolve
    # 512
    xs "你......对我有印象？"

    # 513
    xm "是啊，觉得你很眼熟，不过想不太起来了，不然我肯定会认识你啊。"

    # 514
    xs "其实，我们在宁宁的课外活动课上见过。"

    show xiaomei s23 at ch_right with dissolve
    # 515
    xm "那怪不得，我觉得你亲切呢。"

    # 516
    xm "原来是妹夫啊。"

    show xiaoshuai s45 at ch_left with dissolve
    # 517
    xs "不不不，那时候我还不认识她。"

    # 518
    xm "其实我妹妹很可爱的。"

    # 519
    xs "嗯，嗯。"

    show xiaomei s24 at ch_right with dissolve
    # 520
    xm "老实交代，你喜欢宁宁哪一点呢？"

    # 521
    act "小帅答不上来，转移话题。"

    # 522
    xs "我这有冰水，我帮你敷一下吧。"

    # 523
    act "小美看着小帅认真的样子。"

    # 524
    xm "宁宁可真有眼光，你很会照顾人哦，真让人羡慕。"

    menu:
        "……要怎么做？"
        "（下定决心）好吧，我承认，其实我是真的很喜欢宁宁的":
            jump side_32_1
        "（忍不住了）好吧，我承认，其实我喜欢的是你":
            pass

    show xiaoshuai s47 at ch_left with dissolve
    # 525
    xs "（忍不住了）好吧，我承认，其实我喜欢的是你。"

    # 526
    xs "我靠近宁宁，其实就是为了离你近一点。"

    show xiaomei s39 at ch_right with dissolve
    # 527
    act "小美的表情变得很严肃。"

    show xiaomei s25 at ch_right with dissolve
    # 528
    xm "你怎么能这么做！"

    # 529
    xm "你不知道宁宁对你的感情吗？"

    show xiaoshuai s45 at ch_left with dissolve
    # 530
    xs "你的爱慕者太多了，我没有别的办法，其实我也不想伤害她。"

    # 531
    xm "你这个混蛋，你太无耻了！"

    show xiaomei s25 at ch_center with dissolve
    show ningning s09 at ch_right with dissolve
    # 532
    act "水瓶落地的声音，宁宁出现在大树后面，她骑着车，飞快地逃走了。"

    show xiaomei s26 at ch_left with dissolve
    hide xiaoshuai with dissolve
    # 533
    act "小美也骑上车，焦急地追在宁宁身后。"

    # 534
    act "宁宁哭着，连人带车滚下了山。"

    show xiaoshuai s46 at ch_left with dissolve
    show xiaomei s26 at ch_center with dissolve
    # 535
    act "小帅赶到的时，正好目睹了惨状。"

    show xiaomei s27 at ch_center with dissolve
    show ningning s15 at ch_right with dissolve
    # 536
    act "宁宁倒在血泊中，小美正抱着宁宁的尸体痛哭。"

    show ningning s14 at ch_right with dissolve
    # 537
    act "宁宁似乎还睁着双眼，看着小帅。"

    show xiaoshuai s48 at ch_left with dissolve
    # 538
    act "小帅吓坏了，只想逃跑。"

    hide xiaomei with dissolve
    # 539
    act "小帅挤出人群，踉跄地向前跑，回过头，他看到宁宁在跟着他，身上还带着血迹，血液顺着手指滴下，连成一条线，小帅再一看自己的手，手上也都是血，两个人仿佛连在一起，他跑她就跟，小帅一直向前玩命得跑去。"

    jump ch33

label ch33:
    # 第33场 · 学校食堂·白天·回忆
    scene bg image22 with fade
    # 541
    act "中午吃饭的时间，一些学生围坐在一起边吃边议论八卦。"

    # 542
    tx_a "你们听说了吗？"

    # 543
    tx_a "咱们校花小美疯了。"

    # 544
    tx_b "对对，我有同学看到了，疯疯癫癫的。"

    # 545
    tx_a "因为她妹妹死了，听说是她间接造成的。"

    # 546
    tx_c "就是那个.......长的很......"

    # 547
    tx_a "对，没错！"

    # 548
    tx_a "之前导员派志愿者轮番去照顾她，一群男的可积极了。"

    # 549
    tx_d "想借机泡校花呗。"

    # 550
    tx_a "可谁受得了一个精神病啊，有一回小美差点要跳楼，陪着她那男的也受了极大的惊吓，最后那男的都查出有抑郁倾向了。"

    # 551
    act "几个人边吃边笑。"

    # 552
    tx_c "该！"

    # 553
    tx_c "叫他动机不纯。"

    # 554
    tx_d "后来那男的怎么样了？"

    # 555
    tx_a "治抑郁症去了呗，医生肯定不同意一个精神病去照顾另一个精神病。"

    # 556
    tx_c "中午导员还问我们有没有人申请当志愿者呢，我可不敢去。"

    # 557
    tx_b "那小美也没有其他亲戚，也是可怜。"

    # 558
    tx_a "那我也不去，给多少奖励也不去，保命要紧。"

    show xiaoshuai s01 at ch_center with dissolve
    # 559
    act "小帅坐在理他们不远的桌子前，默默地听着他们的对话。"

    jump ch34

label ch34:
    # 第34场 · 咖啡厅·白天
    scene bg image3 with fade
    show xiaomei s07 at ch_center with dissolve
    # 561
    act "小美坐在一家咖啡厅里，有些迷茫，忙碌的服务员路过她身边，她也不好意思地笑笑。"

    # 562
    act "咖啡厅一角的投影屏，一个顾客正在调换直播节目。"

    # 563
    act "节目停在一则新闻演说节目上，主持人正在播放一个监控拍到的视频画面，是一个骑着车的女孩失足坠山的瞬间，新闻也吸引了小美的注意。"

    show xiaoshuai s17 at ch_left with dissolve
    show xiaomei s07 at ch_right with dissolve
    # 564
    act "这时，投影屏幕正好被一个人挡住了，小帅坐在了小美面前。"

    show xiaoshuai s03 at ch_left with dissolve
    # 565
    xs "对不起对不起，我来晚了。"

    # 566
    xm "你......是我约的人吗？"

    # 567
    xs "是的，你忘了吗？"

    # 568
    xm "嗯。"

    # 569
    xm "我不记得了。"

    show xiaoshuai s17 at ch_left with dissolve
    # 570
    xs "我们是网络相亲认识的，这是我们第一次见面。"

    # 571
    xs "我叫小帅，你是小美，对吗？"

    show xiaomei s08 at ch_right with dissolve
    # 572
    xm "（很不好意思地笑）不好意思，因为我最近吃了药，记性很不好。"

    show xiaoshuai s18 at ch_left with dissolve
    # 573
    xs "没关系，没关系，我也时常会忘事。"

    # 574
    xm "实在抱歉，我不记得在网上相亲的事情了，你是第一次网上相亲吗？"

    # 575
    xs "说实话，并不是，我之前遇到过很多骗子。"

    # 576
    xs "比如卖房卖学历的、甚至直接骗钱的。"

    show xiaomei s07 at ch_right with dissolve
    # 577
    xm "那你不怕我也是？"

    # 578
    xs "从我看到你的那一刻，我就觉得你不是。"

    show xiaomei s08 at ch_right with dissolve
    # 579
    xm "（有点纠结）其实......我都忘了自己为什么会来这家店，也忘了我是不是点过菜了。"

    # 580
    xm "但是我不敢去和服务原确认，怕别人觉得我不正常。"

    # 581
    xs "你不用道歉，是我来晚了。"

    # 582
    xm "还是不要麻烦你了，我不想耽误你的事，对不起，让你的相亲再次失败了，不过为了你好，你还是早点回家吧。"

    # 583
    xs "我没什么事，既然都出来了，那就多了解一下吧。"

    # 584
    xs "咱们重新认识一下。"

    # 585
    xs "你好，我叫小帅，28岁，未婚。"

    show xiaomei s01 at ch_right with dissolve
    # 586
    xm "我叫小美，很高兴认识你。"

    # 587
    act "身后隐隐约约传来视频中主持人的解说："

    # 588
    host "据了解，出事的女孩是本市一所高校即将毕业的学生，记者也向该校的辅导员了解......"

    show xiaoshuai s19 at ch_left with dissolve
    # 589
    xs "（提高音量，盖住了视频声音）你对我，没有什么其他想问的吗？"

    show xiaomei s07 at ch_right with dissolve
    # 590
    xm "（思考）其他的，你刚刚已经都告诉我了呀。"

    # 591
    xm "想不到你的相亲经历这么坎坷。"

    show xiaoshuai s08 at ch_left with dissolve
    # 592
    xs "那你对另一半没有什么要求吗？"

    # 593
    xs "比如物质？"

    show xiaomei s03 at ch_right with dissolve
    # 594
    xm "（摇摇头）不过，有另外一个事情，你得答应我。"

    # 595
    xs "什么事？"

    # 596
    xm "就是我们约会的时候，我想带着我妹妹，她叫宁宁。"

    show xiaoshuai s03 at ch_left with dissolve
    # 597
    xs "（一直把玩着手指）呃......"

    show xiaomei s08 at ch_right with dissolve
    # 598
    xm "我知道这很难接受，所以你可以先考虑，没关系。"

    show xiaoshuai s19 at ch_left with dissolve
    # 599
    xs "我答应你。"

    show xiaomei s01 at ch_right with dissolve
    # 600
    xm "（笑得很开心）真的吗，我还以为你会拒绝。"

    # 601
    xm "你不问问为什么吗？"

    show xiaoshuai s08 at ch_left with dissolve
    # 602
    xs "为什么？"

    show xiaomei s02 at ch_right with dissolve
    # 603
    xm "因为我们的父母很早就不在了，我和妹妹共同继承了遗产，一直相依为命住在一起，不分你我，说好了永远都不分开。"

    show xiaoshuai s19 at ch_left with dissolve
    # 604
    xs "好，我答应你。"

    # 605
    xm "（掏出一张照片）这就是我的妹妹宁宁，"

    # 606
    xm "其实她也来了......"

    # 607
    act "照片上是宁宁。"

    show xiaomei s07 at ch_right with dissolve
    # 608
    xm "你怎么了？"

    show xiaoshuai s03 at ch_left with dissolve
    # 609
    xs "没，没什么，"

    # 610
    xs "我只是觉得你真的很善良，你们感情一定很好。"

    # 611
    act "小美向门外招了招手，门被拉开了，进来的是其他女孩。"

    show xiaomei s01 at ch_right with dissolve
    # 612
    xm "（对着空气）这里！"

    show xiaoshuai s21 at ch_left with dissolve
    # 613
    act "小帅可怜地看着小美。"

    show xiaoshuai s49 at ch_left with dissolve
    show xiaomei s01 at ch_center with dissolve
    show ningning s28 at ch_right with dissolve
    # 614
    act "突然，桌子下探出一只手来，手上缠着一条血红的细线，线的另一端竟是小帅自己，宁宁从桌子下爬了出来，恶狠狠地盯着小帅。"

    # 615
    act "小帅想把线从手指上取下，可是无济于事，线却越缠越紧。"

    # 616
    nn "你怎么来了？"

    # 617
    nn "你怎么配在这里？"

    show xiaoshuai s19 at ch_left with dissolve
    # 618
    xs "我必须来，我可以照顾她。"

    # 619
    nn "你是个罪人。"

    show xiaoshuai s21 at ch_left with dissolve
    # 620
    xs "是的，我有罪，所以我来赎罪了，现在只有我能照顾她了。"

    show ningning s02 at ch_right with dissolve
    # 621
    nn "她会杀了你的。"


    jump ch35

label ch35:
    # 第35场 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s50 at ch_left with dissolve
    show xiaomei s11 at ch_right with dissolve
    # 623
    act "小帅陪小美躺在床上，小美已经熟睡，可小帅还没有睡着。"

    show xiaomei s11 at ch_center with dissolve
    scene bg cg_ning29 with dissolve
    # 624
    act "宁宁平行地贴在房顶，一直盯着小帅。"

    scene bg cg_ning30 with dissolve
    # 625
    act "小帅吓得把头扭过去，宁宁布满黑色血管的脸又出现在小帅的眼前。"

    # 626
    act "小帅深吸一口气，强迫自己闭上眼睛。"

    scene bg image7 with dissolve
    act "【回忆完】"

    jump ch36

label ch36:
    # 第36场 · 医生办公室·白天
    scene bg image20 with fade
    show xiaoshuai s36 at ch_left with dissolve
    show yisheng s04 at ch_right with dissolve
    # 629
    act "医生开好了安眠药，递给小帅。"

    show yisheng s05 at ch_right with dissolve
    # 630
    ys "一次一片，不要多吃。"

    # 631
    xs "谢谢医生。"

    # 632
    act "小帅取了安眠药，把药装进了口袋。"

    jump ch37

label ch37:
    # 第37场 · 小美家客厅·白天
    scene bg image23 with fade
    show xiaoshuai s37 at ch_left with dissolve
    show xiaomei s36 at ch_right with dissolve
    # 634
    act "小美和小帅进了家，小美主动拿出药，用水就着吞了下去。"

    # 635
    xm "我要记下来，从今天起按时吃药。"

    # 636
    xs "我会提醒你的。"

    show xiaomei s38 at ch_right with dissolve
    # 637
    xm "亲爱的，你太辛苦了。"

    # 638
    xm "在我生病的时候，身边没有人的时候，只有你愿意陪着我。"

    # 639
    xs "我不辛苦，我很幸福。"

    show xiaomei s36 at ch_right with dissolve
    # 640
    xm "我一定会努力治好病的，一切都会好起来的。"

    # 641
    xs "嗯，一切都会好起来的。"

    show xiaomei s36 at ch_center with dissolve
    hide xiaoshuai with dissolve
    # 642
    act "小帅起身去厨房给小美倒水，"

    show xiaoshuai s37 at ch_left with dissolve
    show xiaomei s40 at ch_right with dissolve
    # 643
    act "回来的时候，小美已经躺在沙发上睡着了。"

    show xiaoshuai s51 at ch_left with dissolve
    show xiaomei s40 at ch_center with dissolve
    show ningning s31 at ch_right with dissolve
    # 644

    act "小帅看到，沙发的另一侧，就是宁宁，两个人之间的红色细线清晰可见。"

    show xiaoshuai s36 at ch_left with dissolve
    # 645
    act "小帅拿起刚刚小美吃过的药瓶，吞下了同样的药，"

    show xiaoshuai s13 at ch_left with dissolve
    # 646
    act "随后他拿起一旁的线团，织了起来，"

    # 647
    act "宁宁就定定地看着小帅。"

    # 648
    act "小帅也抬起头眼神坚定地看着宁宁。"

    # 649
    xs "我爱小美，我是不会退缩的，我一定会守护好她的。"

    show ningning s10 at ch_right with dissolve
    # 650
    nn "嗯，我也会的。"

    $ persistent.last_ending = "main"  # 主线结局 → 标题海报
    jump ending  # 全剧结束，进入结局页

# ============================================================
# 支线剧本（3 条支线 · 9 个分场）—— 由「支线场景拆解」表自动生成
# 红字（与主线共用）行已跳过：进入支线前主线已播放
# ============================================================

label side_4_1:
    # 支线1 分场 4-1 · 街头斑马线边·白天
    $ side_ensure_bg("image29")  # 流程页直进兜底：主线跳入时 bg image29 已在显示
    hide nanren
    hide ningning
    hide nvshengjia
    hide xiaomei
    hide xiaoshuai
    hide yisheng
    $ persistent.side_entered = set((persistent.side_entered or set()) | {"4-1"})
    show xiaoshuai s52 at ch_center with dissolve
    # 支1-004
    act "耐心被耗尽。"

    # 支1-005

    act "小帅突然起跑，冲向对面。"

    hide xiaoshuai with dissolve
    # 支1-006
    act "“💥”轰然的撞击声伴随着尖锐的刹车声，小帅被正在加速过马路的货车撞飞。"

    show xiaoshuai s53 at ch_center with dissolve
    # 支1-007
    act "小帅躺在地上，血慢慢从他的身下渗流出来。"

    # 支1-008
    act "人群中嘈杂的尖叫声伴随着“快报警”的交谈声。"


    scene bg image30 with fade
    # 支1-009
    act "镜头向上攀，看向天空。"

    # 支1-010
    act "（全剧终）"

    $ persistent.last_ending = "crash"  # 被货车撞死 → 标题海报
    call dev_check_crash  # 首次达成 → 开发者工作室彩蛋（结束后接游戏结束页）
    jump ending  # 本支线以「全剧终」结束

label side_15_1:
    # 支线2 分场 15-1 · 缆车·白天
    $ side_ensure_bg("image12")  # 流程页直进兜底：主线跳入时 bg image12 已在显示
    hide nanren
    hide ningning
    hide nvshengjia
    hide xiaomei
    hide xiaoshuai
    hide yisheng
    $ persistent.side_entered = set((persistent.side_entered or set()) | {"15-1"})
    show xiaoshuai s31 at ch_left with dissolve
    show xiaomei s41 at ch_center with dissolve
    show ningning s18 at ch_right with dissolve
    # 支2-003

    act "小帅拉起小美，小美刻意往后闪了一下给宁宁让出道。"

    # 支2-004
    act "宁宁闪身先上了缆车。"

    show xiaoshuai s28 at ch_left with dissolve
    show xiaomei s20 at ch_center with dissolve
    # 支2-005
    act "小帅和小美这才上车。"

    # 支2-006
    act "缆车的门关上。"

    show ningning s32 at ch_right with dissolve
    # 支2-007
    act "缆车在移动，车厢里宁宁挑衅的看了一眼小帅。"


    show xiaoshuai s54 at ch_left with dissolve
    show xiaomei s42 at ch_center with dissolve
    # 支2-008
    act "小帅看到了宁宁的目光，他有点忿怒，但看到小美在开心的拍照，还是压抑住了自己的情绪。"

    hide xiaoshuai with dissolve
    hide xiaomei with dissolve
    hide ningning with dissolve
    # 支2-009
    act "缆车离地面越来越远。"


label side_15_2:
    # 支线2 分场 15-2 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s22 at ch_left with dissolve
    show xiaomei s11 at ch_right with dissolve
    # 支2-011
    act "小帅看着熟睡的小美，轻轻抚摸着小美的头发。"

    show xiaoshuai s11 at ch_left with dissolve
    # 支2-012
    act "小帅忽然发现小美后脑勺的发丝上有一根很细的红线，起初他以为是头发，想帮她顺好，细看发现这根线很长，一直延伸到屋外。"

    show xiaoshuai s11 at ch_center with dissolve
    hide xiaomei with dissolve
    # 支2-013
    act "小帅拉着那根细线，朝着线延伸的方向走出房门。"


label side_15_3:
    # 支线2 分场 15-3 · 宁宁卧室门外·夜晚
    scene bg image31 with fade
    # 支2-015
    act "宁宁卧室的门虚掩着，卧室里的光亮透了出来。"

    show xiaoshuai s11 at ch_center with dissolve
    # 支2-016
    act "小帅拉着那根细细的红线，看到红线分明是从宁宁的卧室里延伸出来的。"

    # 支2-017

    act "小帅从门缝里看向屋内。"


label side_15_4:
    # 支线2 分场 15-4 · 宁宁卧室·夜晚
    scene bg image16 with fade
    show ningning s33 at ch_center with dissolve
    # 支2-019
    act "宁宁正在对着镜子一下一下的梳头，镜子里是她丑陋的脸庞。"

    # 支2-020
    act "那根红线分明就绑在宁宁的手上，随着宁宁手部的动作一下一下上下翻飞。"

    show ningning s36 at ch_center with dissolve
    # 支2-021
    act "宁宁仿佛通过镜子看到了什么，她的表情一凛。"

    # 支2-022
    act "宁宁起身走向门口。"

    # 支2-023
    act "她猛地拉开门。"

    scene bg image31 with fade
    # 支2-024
    act "门外什么都没有。"


label side_15_5:
    # 支线2 分场 15-5 · 小美卧室·夜晚
    scene bg image7 with fade
    show xiaoshuai s05 at ch_center with dissolve
    # 支2-026
    act "小帅靠在门上，大口的喘着粗气，仍然心有余悸。"

    show xiaoshuai s23 at ch_center with dissolve
    # 支2-027
    act "小帅看向小美。"

    show xiaoshuai s23 at ch_left with dissolve
    show xiaomei s43 at ch_right with dissolve
    # 支2-028

    act "小美在睡梦中露出甜美的笑容。"


label side_15_6:
    # 支线2 分场 15-6 · 支线分场 15-6
    # 支2-030
    "那天站在宁宁的卧室门口，我忽然失去了探究真相的勇气，小美是快乐的，爱我的，她愿意永远跟我在一起，这不就是我一直梦寐以求的么，我还需要真相做什么呢？"

    # 支2-031
    "至于宁宁……就当作是小美有一个需要终身照顾的残疾妹妹好了，幸福的生活怎么会没有代价呢。"

    scene bg image32 with fade
    show xiaoshuai s57 at ch_left with dissolve
    show xiaomei s20 at ch_right with dissolve
    # 支2-032
    act "镜头一：公园里，小帅和小美手拉着手散步，小美手里拿着冰激凌，跟小帅有说有笑，小帅的表情也很开心，头顶的红线把两人连在一起。"

    show xiaomei s20 at ch_center with dissolve
    show ningning s18 at ch_right with dissolve
    # 支2-033
    act "他们的身后，虽然有点距离，宁宁不紧不慢的跟着他们，她的手里也拿着冰激凌。"

    # 支2-034
    act "宁宁手腕上的红线系在小美的头发里，细细的红线若隐若现。"

    scene bg image33 with fade
    show xiaoshuai s15 at ch_left with dissolve
    show xiaomei s44 at ch_right with dissolve
    # 支2-035
    act "镜头二：小美家客厅里，小帅和小美坐在沙发上，两人一起看电视。"

    show xiaoshuai s59 at ch_left with dissolve
    # 支2-036
    act "小帅轻轻环抱着小美。"

    show xiaoshuai s60 at ch_left with dissolve
    # 支2-037
    act "小帅看着小美，目光偶尔又越过小美飘向小美的后方，表情始终有点局促和不安。"

    # 支2-038
    act "小美一边看电视一边吃着橘子，她转头看看小帅，发现小帅在看向别处，伸手挡开小帅的脸，让他专心看电视。"

    show xiaomei s45 at ch_right with dissolve
    # 支2-039
    act "小美脸上是幸福而满足的表情。"

    show xiaomei s45 at ch_center with dissolve
    show ningning s31 at ch_right with dissolve
    # 支2-040
    act "宁宁坐在沙发最边上，她也看着电视，手里也拿着橘子。"

    show ningning s35 at ch_right with dissolve
    # 支2-041
    act "宁宁脸上也有笑容，只是那笑容中带着一些讥讽和冷酷。"

    hide xiaoshuai with dissolve
    hide xiaomei with dissolve
    hide ningning with dissolve
    # 支2-042
    act "（全剧终）"

    $ persistent.last_ending = "cable"  # 支线二·缆车让路 → 标题海报
    jump ending  # 本支线以「全剧终」结束

label side_32_1:
    # 支线3 分场 32-1 · 郊外山路·白天·回忆
    $ side_ensure_bg("image17")  # 流程页直进兜底：主线跳入时 bg image17 已在显示
    hide nanren
    hide ningning
    hide nvshengjia
    hide xiaomei
    hide xiaoshuai
    hide yisheng
    $ persistent.side_entered = set((persistent.side_entered or set()) | {"32-1"})
    show xiaoshuai s47 at ch_left with dissolve
    show xiaomei s24 at ch_right with dissolve
    # 支3-025

    xs "（下定决心）好吧，我承认，其实我是真的很喜欢宁宁的。"

    show xiaomei s23 at ch_right with dissolve
    # 支3-026
    act "小美的表情非常喜悦。"

    # 支3-027
    xm "那你说，你喜欢的是宁宁的哪一点？"

    show xiaoshuai s55 at ch_left with dissolve
    # 支3-028
    xs "（有点羞涩）宁宁懂得多，又耐心，跟她在一起看起来是我在照顾她，其实很多事情我不知道该怎么办，宁宁总是有办法。"

    # 支3-029
    xs "就好像刚扭了脚需要冰敷，然后再热敷，也是宁宁告诉我的。"

    # 支3-030
    xm "（笑）你这说的倒是实话，别看我们家宁宁在外面不爱说话，其实她最贴心，最会照顾人。"

    # 支3-031
    nn "（笑）你俩背着我是不是在说我的坏话呀。"

    show xiaomei s23 at ch_center with dissolve
    show ningning s20 at ch_right with dissolve
    # 支3-032
    act "宁宁出现在大树后面，她笑着走过来"

    show xiaoshuai s58 at ch_left with dissolve
    # 支3-033
    act "小帅回头看到宁宁，高兴的笑起来，赶紧站起来拉过宁宁。"

    # 支3-034
    xm "（故意开玩笑）对啊，我俩就是在说你坏话呢。"

    # 支3-035
    act "三个人都笑了起来。"

    # 支3-036
    act "小帅和宁宁一起把小美扶了起来。"

    # 支3-037
    nn "你慢一点啊，看看还疼不疼。"

    show xiaomei s26 at ch_center with dissolve
    show ningning s34 at ch_right with dissolve
    # 支3-038
    act "宁宁搀扶着小美，走了没两步，忽然趔趄一下，两个人差点摔倒，她们脚下就是石头的边缘。"

    # 支3-039
    "（同时尖叫）啊！"

    show xiaoshuai s56 at ch_left with dissolve
    # 支3-040

    act "关键时刻，小帅一把扶住了宁宁，并且挡在了宁宁身体的外侧。"

    # 支3-041
    act "宁宁和小美这才站稳。"

    # 支3-042
    act "宁宁心有余悸的看向小帅。"

    # 支3-043
    nn "吓死我了。"

    show xiaoshuai s44 at ch_left with dissolve
    # 支3-044
    act "小帅安抚宁宁。"

    # 支3-045
    xs "放心吧，有我呢，没事的。"

    # 支3-046
    act "两人一左一右，搀扶着小美。"


label side_32_2:
    # 支线3 分场 32-2 · 郊外山路·白天·回忆
    scene bg image17 with fade
    show xiaoshuai s42 at ch_left with dissolve
    show ningning s20 at ch_right with dissolve
    # 支3-048
    act "山路上，小帅和宁宁各骑一辆自行车。"

    show xiaomei s23 at ch_center with dissolve
    # 支3-049
    act "小美坐在小帅的自行车后座上。"

    # 支3-050
    act "宁宁看看用力蹬车的小帅，感觉非常幸福。"

    # 支3-051
    nn "小帅，你会永远对我这么好么？"

    show xiaoshuai s47 at ch_left with dissolve
    # 支3-052

    act "小帅看了看宁宁，一脸认真。"

    # 支3-053
    xs "只要你愿意，我会永远爱你，照顾你。"

    # 支3-054
    act "宁宁的脸上露出幸福的笑容。"

    # 支3-055
    act "坐在小帅后边的小美听到这话，脸上也浮现出笑容。"

    hide xiaoshuai with dissolve
    hide ningning with dissolve
    hide xiaomei with dissolve
    # 支3-056
    act "三个人的背影越骑越远。"

    # 支3-057
    act "（全剧终）"

    $ persistent.last_ending = "confess"  # 支线三·山路告白 → 标题海报
    call dev_check_confess  # 首次达成 → 开发者工作室彩蛋（结束后接游戏结束页）
    jump ending  # 本支线以「全剧终」结束

