blocke={
    1024:0,
    512:0,
    256:0,
    128:0,
    64:0,
    32:0,
    16:0,
    8:0,
    4:0,
    2:0,
    1:0
}
 
need=int(input('Benötigter Speicher(MB) '))
use=int(input('Bereits vorhanden(MB) '))
left=need-use
if left>0:
    print("===================================")
    print('Fehlend',left)
    print("===================================")
    for mb,nedd in blocke.items():
        div=left//mb
        if div!=0:
            nedd=1
        left=left%mb
        print('Blocke',mb,':',nedd)
else:
    print("===================================")
    print("Es ist kein Speicher mehr nötig")
    print("===================================")



