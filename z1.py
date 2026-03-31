f=open('logs.txt')

def z1(ln):
    ip = {}
    tl = 0

    for s in ln:
        s = s.strip()
        if not s:
            continue

        tl += 1
        p1 = s.find(' ')
        if p1 == -1:
            continue
        a = s[:p1]

        if a in ip:
            ip[a] += 1
        else:
            ip[a] = 1
    ip_l = sorted(ip.items(), key=lambda x: x[1], reverse=True)
    print("\nIP:")
    c = 0
    for ad, cnt in ip_l:
        if c >= 5:
            break
        pr = (cnt * 100) / tl
        print(f"{ad} - {cnt} запросов ({pr:.1f}%)")
        c += 1


def z2(ln):
    st = {}
    tl = 0

    for s in ln:
        s = s.strip()
        if not s:
            continue

        tl += 1

        p1 = s.find('"')
        if p1 == -1:
            continue
        p2 = s.find('"', p1 + 1)
        if p2 == -1:
            continue

        aft = s[p2 + 1:].strip().split()
        if len(aft) >= 2:
            try:
                cd = int(aft[0])
            except:
                cd = 0
        else:
            cd = 0

        if cd in st:
            st[cd] += 1
        else:
            st[cd] = 1
    st_l = sorted(st.items(), key=lambda x: x[1], reverse=True)
    print("\n статусы:")
    for cd, cnt in st_l:
        pr = (cnt * 100) / tl
        print(f"{cd} - {cnt} запросов ({pr:.1f}%)")


def z3(ln):
    pt = {}

    for s in ln:
        s = s.strip()
        if not s:
            continue

        p1 = s.find('"')
        if p1 == -1:
            continue
        p2 = s.find('"', p1 + 1)
        if p2 == -1:
            continue

        r = s[p1 + 1:p2]
        rp = r.split()

        if len(rp) >= 2:
            pa = rp[1]
        else:
            pa = "/"

        if pa in pt:
            pt[pa] += 1
        else:
            pt[pa] = 1
    pt_l = sorted(pt.items(), key=lambda x: x[1], reverse=True)
    print("\n 3 популярных пути:")
    c = 0
    for pa, cnt in pt_l:
        if c >= 3:
            break
        print(f"{pa} - {cnt} запросов")
        c += 1


def z4(ln):
    sz = 0

    for s in ln:
        s = s.strip()
        if not s:
            continue

        p1 = s.find('"')
        if p1 == -1:
            continue
        p2 = s.find('"', p1 + 1)
        if p2 == -1:
            continue

        aft = s[p2 + 1:].strip().split()
        if len(aft) >= 2:
            try:
                sz += int(aft[1])
            except:
                pass
    print(f"\n размер: {sz} байт")
z1(f)
z2(f)
z3(f)
z4(f)