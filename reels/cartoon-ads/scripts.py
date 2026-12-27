"""三支卡通产品短片的文稿（参考林鈺妃的题材，改写成龄姐姐的话；不用她的画面和声音）。
每一句：text = 配音和字幕；head = 上方大字；show = 中间的图（产品编号或图标）。"""
VIDEOS = {
    "1-面膜锁水": [
        dict(text="面膜敷了几百片，皮肤还是干？", head="敷了几百片面膜|皮肤还是干？", show=["masks"]),
        dict(text="你可能少了最后一步！", head="少了|最后一步！", show=["alert"]),
        dict(text="先用BIO雪肌面膜，帮肌肤补满水分。", head="BIO 雪肌面膜|补满水分", show=["BIO", "drops"]),
        dict(text="敷完，再薄薄擦一层9号保湿修护霜，", head="再薄擦|9号", show=["9"]),
        dict(text="把水分锁在肌肤里。", head="把水分|锁住", show=["9", "lock"]),
        dict(text="这一步，你做到了吗？留言告诉龄姐姐！", head="这一步|你做到了吗？", show=["chat"]),
    ],
    "2-脸颊膨润": [
        dict(text="瘦了三公斤，脸怎么看起来老了十岁？", head="瘦了3公斤|却老了10岁？", show=["scale"]),
        dict(text="脸颊一凹，整个人就显老。", head="脸颊一凹|就显老", show=["cheek"]),
        dict(text="8号赋活菁华霜，加上10号精纯C液，", head="8号 + 10号", show=["8", "10"]),
        dict(text="让肌肤看起来更膨润、更紧致。", head="更膨润|更紧致", show=["8", "10", "sparkle"]),
        dict(text="想知道怎么搭配？私讯龄姐姐！", head="怎么搭配？|私讯龄姐姐", show=["chat"]),
    ],
    "3-脸垮了": [
        dict(text="女人过了五十岁，最怕的不是皱纹，", head="50岁以后|最怕的不是皱纹", show=["wrinkle"]),
        dict(text="是脸垮了！", head="是|脸垮了！", show=["alert"]),
        dict(text="3号，淡化细纹；", head="3号|淡化细纹", show=["3"]),
        dict(text="8号，让肌肤膨润；", head="8号|膨润", show=["3", "8"]),
        dict(text="10号，帮助紧致。", head="10号|紧致", show=["3", "8", "10"]),
        dict(text="三瓶调和，像我这样，轻轻擦开。", head="三瓶调和|轻轻擦开", show=["3", "8", "10", "mix"]),
        dict(text="想学怎么用？私讯龄姐姐！", head="想学怎么用？|私讯龄姐姐", show=["chat"]),
    ],
}
VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "+6%"
