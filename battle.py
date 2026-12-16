"""Key poses in stream-space (0..466 x 0..350). Entries are (arrival time, x, y).
The renderer interpolates only the last few seconds before each arrival.
Duplicate poses give an explicit start time for longer moves.
"""
import csv
scenes=list(csv.DictReader(open("timeline.tsv",encoding="utf8"),delimiter="|"))
for i,row in enumerate(scenes):
    for k in ("round","sec","stream"):row[k]=int(row[k])
    row["end"]=int(scenes[i+1]["sec"]) if i+1<len(scenes) else 300
# Scores at the close of each player turn, including the starting 10 each.
# Opponent-turn scoring is posted where the broadcast shows it.
scores=[(0,10,10),(42,10,13),(57,10,13),(59,10,23),(98,10,34),
        (104,18,34),(145,29,34),(150,29,49),(168,29,54),(185,34,54),
        (190,34,56),(193,42,56),(202,55,56),(209,58,56),(217,58,61),
        (230,58,71),(239,66,71),(247,79,71),(259,79,85),(277,90,85),(281,95,85),(284,95,89)]
# Clockwise rotation of Layout C, using the dimensions of the supplied map.
def layout(x,y):return (854-y)*466/557,(x-181)*350/410
objectives=[layout(*p) for p in [(264,398),(304,754),(358,595),(414,557),(468,398),(508,754)]]
# Initial deployment is schematic. Label only the highlighted units in dense areas.
units={}
def unit(key,name,shape,stop,*poses):
    units[key]=(name,shape,stop,poses)
unit("B","Outriders I","bike",165.7,(0,302,46),(51,350,127),(93,382,116),(109,259,203),(113,247,235),(162,239,221))
unit("L","Outriders II","bike",310,(0,107,54),(49,96,49),(113,178,39),(195,70,48),(242,26,159),(277,26,308))
unit("G","Sang. Guard","wing",222,(0,235,65),(50,184,108),(108,121,190),(113,105,249),(141,108,267),(175,120,287),(193,160,271),(202,202,254),(209,249,243),(219,262,238))
unit("D","Ballistus","heavy",87.6,(0,339,54),(49,330,95))
unit("T","Terminators","heavy",244.5,(71,309,57),(121,328,57),(186,337,56),(207,358,108),(240,417,103))
unit("V","Vanguard","wing",257,(0,214,41),(52,200,74),(111,190,120),(198,239,174),(209,277,211),(240,250,178),(243,267,209))
unit("W","Vanguard II","wing",254,(109,390,41),(122,381,62),(201,317,161),(210,311,214),(240,330,178),(244,308,210))
unit("S","Thunderstrike","jet",310,(0,266,57),(50,264,68),(117,239,41),(197,155,131),(243,190,123))
unit("F","Land Speeder","jet",310,(0,68,56),(194,56,78),(241,29,105))
unit("A","Invader ATV","bike",245,(0,301,82),(51,349,74),(112,430,85),(197,371,75),(240,414,73))
unit("I","Inceptors","wing",44,(0,394,41))
unit("J","Inceptors","wing",159,(116,431,39))
unit("K","Inceptors","wing",264,(194,44,299),(241,35,276))
unit("P","Inceptors","wing",310,(279,439,253))
unit("n","Nightbringer","shard",186,(62,436,53),(85,365,79),(126,351,82))
unit("k","Nekrosor","shard",198.6,(67,28,118),(155,29,143))
unit("o","Ophydians","blade",94.8,(64,444,25),(90,404,90))
unit("p","Ophydians","blade",310,(0,388,324),(39,373,320),(57,412,318),(154,411,316),(219,436,74),(253,391,107))
unit("a","Immortals I","line",176.2,(0,92,295),(76,97,301),(140,93,298),(157,122,316))
unit("b","Immortals II","line",310,(0,204,307),(41,218,285),(65,249,262),(153,262,265),(163,268,234),(211,257,274),(219,289,275),(246,278,250),(256,246,196))
unit("c","Immortals III","line",310,(0,366,296),(42,381,283),(155,372,289),(218,334,279),(246,303,255),(256,295,225))
unit("r","Reanimator","core",310,(0,243,313),(43,260,283),(65,290,246),(154,293,260),(220,332,319),(254,317,287))
unit("h","Barge","jet",310,(0,306,310),(41,293,295),(68,295,219),(162,282,303),(221,191,321),(255,217,271))
unit("s","Szeras","core",310,(0,416,309),(60,383,325),(208,302,297),(219,313,231))
focus=[
 "", "BLG","abc","bh","BD","nk","Tn","Dn","Bo","GB","SnJT","Tn","Ga",
 "rb","bB","Ga","nT","SkL","GVW","Gc","L","VK","bh","K","LP",""]
# Declared action origin, target, and impact window. Streaks indicate an exchange.
bursts=[(81,"n","T",1.6),(86,"n","D",1.6),(93,"B","o",1.7),
 (116,"S","n",2.4),(119,"J","n",1.7),(127,"T","n",3.3),(132,"n","T",2),
 (138,"G","a",2.2),(153,"r","b",3),(163,"b","B",2.7),(174,"G","a",2.1),
 (184,"T","n",1.95),(193,"S","k",2.5),(196,"L","k",2.6),(209,"G","b",2),
 (212,"V","b",2),(219,"c","G",3),(242,"W","s",2),(243,"p","A",2),(254,"b","V",2.5)]
impacts=[(87.6,"D"),(94.8,"o"),(165.7,"B"),(176.2,"a"),(186,"n"),(198.6,"k"),(222,"G"),(245,"A"),(257,"V")]
