# Solver labirin: bitset BFS dua arah dengan bilangan bulat besar Python (satu bit per sel).
# Tiap baris diberi padding dinding di kedua sisi agar geseran horizontal tidak melingkar;
# satu level BFS = empat geseran frontier (kiri/kanan/atas/bawah) di-AND mask sel terbuka
# yang belum dikunjungi sisi itu. Frontier start dan exit diperluas bergantian; berhenti
# saat frontier satu sisi menyentuh wilayah sisi lain, jawaban jumlah kedua jarak.
import os,sys
T1=bytes.maketrans(b".#",b"10")
T2=bytes.maketrans(b"SE",b"11")
def solve(data):
    tok=data.translate(T1).split()
    if not tok:
        return b""
    t=int(tok[0]);i=1;out=[]
    for _ in range(t):
        r=int(tok[i]);c=int(tok[i+1]);i+=2
        w=c+2
        joined=b"0"+b"00".join(tok[i:i+r])+b"0";i+=r
        s=joined.find(83);e=joined.find(69)
        openm=int(joined.translate(T2),2)
        total=r*w
        fs=1<<(total-1-s);fe=1<<(total-1-e)
        rems=openm^fs;reme=openm^fe
        vs=fs;ve=fe
        ds=de=0;ans=-1
        while fs and fe:
            fs=((fs<<1)|(fs>>1)|(fs<<w)|(fs>>w))&rems
            if not fs:
                break
            ds+=1;rems^=fs;vs|=fs
            if fs&ve:
                ans=ds+de;break
            fe=((fe<<1)|(fe>>1)|(fe<<w)|(fe>>w))&reme
            if not fe:
                break
            de+=1;reme^=fe;ve|=fe
            if fe&vs:
                ans=ds+de;break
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
