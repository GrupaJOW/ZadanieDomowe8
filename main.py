def build_preorder(tab):
    if not tab:
        return []

    srodek = len(tab) // 2
    korzen = tab[srodek]

    lewa = build_preorder(tab[:srodek])
    prawa = build_preorder(tab[srodek + 1:])

    return [korzen] + lewa + prawa


dane = list(map(int, input().split()))

if len(dane) >= 2 and dane[0] == len(dane) - 1:
    liczby = dane[1:]
else:
    liczby = dane

liczby.sort()

wynik = build_preorder(liczby)

print(*wynik)