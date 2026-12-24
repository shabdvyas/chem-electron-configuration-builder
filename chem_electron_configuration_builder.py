# Aufbau filling order with subshell capacities.
ORDER=[("1s",2),("2s",2),("2p",6),("3s",2),("3p",6),("4s",2),("3d",10),("4p",6),("5s",2),("4d",10),("5p",6),("6s",2),("4f",14),("5d",10),("6p",6),("7s",2)]
ELEMENTS={"H":1,"He":2,"C":6,"N":7,"O":8,"Na":11,"Mg":12,"Al":13,"Si":14,"S":16,"Cl":17,"K":19,"Ca":20,"Fe":26,"Cu":29,"Zn":30,"Br":35,"Ag":47,"Au":79}
def configuration(z):
    left=z; parts=[]
    for subshell,cap in ORDER:
        if left<=0: break
        take=min(cap,left); parts.append((subshell,take)); left-=take
    if left: raise ValueError("atomic number beyond supported range")
    return parts
def config_string(z): return " ".join(f"{s}{n}" for s,n in configuration(z))
def valence_electrons(z):
    cfg=configuration(z); highest=max(int(s[0]) for s,_ in cfg)
    return sum(n for s,n in cfg if int(s[0])==highest)
def main():
    for symbol,z in ELEMENTS.items():
        print(f"{symbol:<3} Z={z:<3} {config_string(z):<45} valence={valence_electrons(z)}")
    assert sum(n for _,n in configuration(26))==26
    assert "3d6" in config_string(26) and "4s2" in config_string(26)
    assert valence_electrons(11)==1 and valence_electrons(17)==7
    print("Self-check passed.")
if __name__=="__main__": main()
