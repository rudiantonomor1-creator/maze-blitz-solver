# Solver labirin: bitset BFS dengan bilangan bulat besar Python (satu bit per sel).
# Tiap baris diberi padding dinding di kedua sisi agar geseran horizontal tidak melingkar;
# satu level BFS = empat geseran frontier (kiri/kanan/atas/bawah) di-AND mask sel terbuka
# yang belum dikunjungi, jarak bertambah tiap level sampai bit exit tercapai atau frontier kosong.
import os,sys
T=bytes.maketrans(b".#SE",b"1011")
def solve(data):
    tok=data.split()
    if not tok:
        return b""
    t=int(tok[0]);i=1;out=[]
    for _ in range(t):
        r=int(tok[i]);c=int(tok[i+1]);i+=2
        w=c+2;openm=0;s=e=-1
        for row in range(r):
            line=tok[i];i+=1
            openm=(openm<<w)|int(b"0"+line.translate(T)+b"0",2)
            if s<0:
                p=line.find(83)
                if p>=0:s=row*w+p+1
            if e<0:
                p=line.find(69)
                if p>=0:e=row*w+p+1
        total=r*w
        frontier=1<<(total-1-s);exitb=1<<(total-1-e)
        rem=openm^frontier
        d=0;ans=-1
        while frontier:
            frontier=((frontier<<1)|(frontier>>1)|(frontier<<w)|(frontier>>w))&rem
            if not frontier:
                break
            d+=1
            if frontier&exitb:
                ans=d;break
            rem^=frontier
        out.append(str(ans))
    return ("\n".join(out)+"\n").encode()
def main():
    try:
        names=os.listdir("/input")
    except OSError:
        names=[]
    if names:
        name=names[0]
        with open("/input/"+name,"rb") as f:
            data=f.read()
        res=solve(data)
        stem=name[:-3] if name.endswith(".in") else name.rsplit(".",1)[0]
        os.makedirs("/output",exist_ok=True)
        with open("/output/"+stem+".out","wb") as f:
            f.write(res)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
main()
