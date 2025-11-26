def removal_game(n, lista):
    dp = [[0] * n for _ in range(n)]

    # főátló feltöltése az egy elemet tartalmazó intervalumokból
    # nem kell választani
    for l in range(n):
        dp[l][l] = lista[l]

    # nullás indexről kezdve és a főátló iterációját kihagyva
    for hossz in range(0, n-1):
        for l in range(0, n-hossz-1):
            r = l+1+hossz
            # iteráció ellenőrzése
            #print(f"{l}-{r}")
            dp[l][r] = max(lista[l] - dp[l + 1][r], lista[r] - dp[l][r - 1])

    # dp tábla ellenőrzése
    #print(dp)

    # a dp jobb felső sarkában lévő elem segítségével meg lehet kapni az első számot egyenletek felállírásával
    # számok az eredeti tesztesetnél: 4 5 1 3
    # összegük: 13
    # 13=A+B
    # dp tábla jobb felső sarkában: 3 a részfeladatok eredményeképp
    # 3=A-B
    # 16=2A
    # első játékos pontja: (jobb felső dp előny+lista összege)/2

    print(int((dp[0][n - 1] + sum(lista)) / 2))

n = int(input())
#lista = [4, 5, 1, 3]
lista = list(map(int, input().split()))

removal_game(n, lista)

