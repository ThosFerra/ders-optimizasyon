${}ax + by=c{}$ bir doğsu denklemidir
${}ax+by\leq 0{}$ doğrunun bir tarafında kalan noktalar kümesidir

örnek:
${}2x+3y<6{}$;
${}x=0\to y=2{}$
${}y=0\to x=3{}$

Eşitsizliği sağlayan noktalar doğrunun alt yarım düzleminde toplanır; aşağıdaki grafikte bu bölge taranmıştır.

```tikz
%!tikz libraries=patterns
%!tikz border=4pt
\begin{tikzpicture}[scale=0.85,>=stealth]
	% ---------- 2x+3y<6 : cozum (yarim duzlem) bolgesi ----------
	\fill[pattern=north east lines,pattern color=blue!65]
		(-3,4) -- (6,-2) -- (6,-3) -- (-3,-3) -- cycle;

	% ---------- eksenler ----------
	\draw[->,thick] (-3,0) -- (6,0) node[above right] {$x$};
	\draw[->,thick] (0,-3) -- (0,4) node[above] {$y$};
	\foreach \t in {-2,-1,1,2,3,4,5}
		\draw[thin] (\t,0.08) -- (\t,-0.08);
	\foreach \t in {-2,-1,1,2,3}
		\draw[thin] (0.08,\t) -- (-0.08,\t);

	% ---------- 2x+3y=6 dogrusu ----------
	\draw[very thick,red!70!black] (-3,4) -- (6,-2)
		node[pos=0.62,above,fill=white,inner sep=1.5pt] {$2x+3y=6$};

	% ---------- eksen kesisimleri ----------
	\fill[blue!70!black] (3,0) circle (2pt);
	\fill[blue!70!black] (0,2) circle (2pt);
	\node[below right,fill=white,inner sep=1pt] at (0,0) {$O$};
	\node[below right,fill=white,inner sep=1pt] at (3,0) {$3$};
	\node[above left,fill=white,inner sep=1pt] at (0,2) {$2$};

	% ---------- bolge etiketi ----------
	\node[fill=white,inner sep=2pt] at (-1.7,-1.2) {$2x+3y<6$};
\end{tikzpicture}
```

## LİNEER OPTİMİZASYON PROBLEMLERİNİN GEOMETRİK YÖNTEMLE ÇÖZÜMÜ
örnek
amaç fonksiyonumuz ${}max\space3x+2y{}$ olsun
${}2x+3y\leq 12\to x=6,\space y=4{}$ 
${}2x+y\leq 8\to x=4,\space y=8{}$ 
${}x,y\geq 0{}$ koşullarına göre bir grafik hazırladığımızda alttaki grafiği elde ederiz

```tikz
%!tikz libraries=patterns
%!tikz border=4pt
\begin{tikzpicture}[scale=0.85,>=stealth]
	% ---------- uygun (ortak) bolge ----------
	\fill[pattern=north east lines,pattern color=blue!65]
		(0,0) -- (4,0) -- (3,2) -- (0,4) -- cycle;

	% ---------- eksenler ----------
	\draw[->,thick] (-1.5,0) -- (7.5,0) node[above right] {$x$};
	\draw[->,thick] (0,-1) -- (0,9) node[above] {$y$};
	\foreach \t in {1,2,3,4,5,6,7}
		\draw[thin] (\t,0.08) -- (\t,-0.08);
	\foreach \t in {1,2,3,4,5,6,7,8}
		\draw[thin] (0.08,\t) -- (-0.08,\t);

	% ---------- kisit dogrulari ----------
	\draw[very thick,violet!70!black] (-1.5,5) -- (7.5,-1)
		node[pos=0.22,above,fill=white,inner sep=1.5pt] {$2x+3y=12$};
	\draw[very thick,red!70!black] (-0.5,9) -- (4.5,-1)
		node[pos=0.25,above,fill=white,inner sep=1.5pt] {$2x+y=8$};

	% ---------- amac fonksiyonu dogrusu ----------
	\draw[very thick,dashed,green!60!black] (1,5) -- (5,-1)
		node[pos=0.25,below right,fill=white,inner sep=1.5pt] {$3x+2y=13$};

	% ---------- en iyi nokta ----------
	\fill[green!60!black] (3,2) circle (2pt);
	\node[above right,fill=white,inner sep=1.5pt] at (3,2) {$C(3,2)$};

	% ---------- eksen kesisimleri ----------
	\node[below,fill=white,inner sep=1pt] at (4,0) {$4$};
	\node[below,fill=white,inner sep=1pt] at (6,0) {$6$};
	\node[left,fill=white,inner sep=1pt] at (0,4) {$4$};
	\node[left,fill=white,inner sep=1pt] at (0,8) {$8$};
	\node[below right,fill=white,inner sep=1pt] at (0,0) {$O$};
\end{tikzpicture}
```

Taralı bölge, bütün kısıtların **birlikte** sağlandığı uygun (feasible) bölgedir. Bu bölgenin köşe noktaları:
${}(0,0),\ (4,0),\ (3,2),\ (0,4){}$

| köşe noktası | ${}Z=3x+2y{}$ |
| ------------- | --------------- |
| ${}(0,0){}$   | ${}0{}$         |
| ${}(4,0){}$   | ${}12{}$        |
| ${}(3,2){}$   | ${}13{}$ ← en iyi |
| ${}(0,4){}$   | ${}8{}$         |

Amaç fonksiyonu ${}3x+2y{}$ doğrusu uygun bölgeye yalnızca ${}C(3,2){}$ noktasında teğet olduğundan en iyi çözüm:

${}x=3,\quad y=2,\quad Z_{max}=13{}$

Bu ifadeyi adımsal olarak açıkladığımızda karşımıza şöyle adımlar çıkmaktadır
1-Eşitsizlikler sisteminin (kısıtların) çözüm kümesini bul
2-çözüm kümesinin köşe noktalarının koordinatlarını hesapla
3-amaç fonksiyonunun köşe noktalardaki değerini hesapla
4-Max veya min değere karşılık gelen nokta optimal çözümdür 

Örnek:
$${}2x_{1}+2x_{2}<6\to x_{1}=3,\space x_{2}=3\\x_{1}+2x_{2}\geq 2\to x_{1}=2,\space x_{2}=1{}\\x_{1},x_{2}\geq 0$$
```tikz
%!tikz libraries=patterns
%!tikz border=4pt
\begin{tikzpicture}[scale=0.9,>=stealth]
	% ---------- yarim duzlem 1: 2x1+2x2<6 (mavi) ----------
	\fill[blue!30,opacity=0.45] (-1,4) -- (4,-1) -- (-1,-1) -- cycle;
	% ---------- yarim duzlem 2: x1+2x2>=2 (kirmizi) ----------
	\fill[red!30,opacity=0.45] (-1,1.5) -- (4,-1) -- (5,-1) -- (5,4) -- (-1,4) -- cycle;

	% ---------- ORTAK (uygun) bolge: tarali ----------
	\fill[pattern=north east lines,pattern color=blue!70!black]
		(2,0) -- (3,0) -- (0,3) -- (0,1) -- cycle;

	% ---------- eksenler ----------
	\draw[->,thick] (-1,0) -- (5,0) node[above right] {$x_1$};
	\draw[->,thick] (0,-1) -- (0,4) node[above] {$x_2$};
	\foreach \t in {1,2,3,4}
		\draw[thin] (\t,0.08) -- (\t,-0.08);
	\foreach \t in {1,2,3}
		\draw[thin] (0.08,\t) -- (-0.08,\t);

	% ---------- kisit dogrulari ----------
	\draw[very thick,dashed,red!70!black] (-1,4) -- (4,-1)
		node[pos=0.22,above right,fill=white,inner sep=1.5pt] {$2x_1+2x_2=6$};
	\draw[very thick,yellow!70!black] (-2,2) -- (4,-1)
		node[pos=0.8,below,fill=white,inner sep=1.5pt] {$x_1+2x_2=2$};

	% ---------- yarim duzlem etiketleri ----------
	\node[fill=white,inner sep=1.5pt] at (0.9,-0.65) {$2x_1+2x_2<6$};
	\node[fill=white,inner sep=1.5pt] at (3.3,2.3) {$x_1+2x_2\ge2$};
	\node[fill=white,inner sep=2pt] at (0.9,1.4) {$D$};

	% ---------- kose noktalari ----------
	\fill[blue!70!black] (0,1) circle (1.5pt);
	\fill[blue!70!black] (0,3) circle (1.5pt);
	\fill[blue!70!black] (2,0) circle (1.5pt);
	\fill[blue!70!black] (3,0) circle (1.5pt);

	% ---------- eksen kesisimleri ----------
	\node[below,fill=white,inner sep=1pt] at (2,0) {$2$};
	\node[below,fill=white,inner sep=1pt] at (3,0) {$3$};
	\node[left,fill=white,inner sep=1pt] at (0,1) {$1$};
	\node[left,fill=white,inner sep=1pt] at (0,3) {$3$};
	\node[below right,fill=white,inner sep=1pt] at (0,0) {$O$};
\end{tikzpicture}
```

İki eşitsizliğin **ortak (kesişim) bölgesi** taralı olarak gösterilmiştir:

- **mavi alan** → ${}2x_{1}+2x_{2}<6{}$ yarım düzlemi
- **kırmızı alan** → ${}x_{1}+2x_{2}\geq 2{}$ yarım düzlemi
- **taralı alan** → ikisinin kesişimi, yani uygun bölge ${}D{}$

| köşe noktası | ${}2x_{1}+2x_{2}{}$ | ${}x_{1}+2x_{2}{}$ | ${}<6{}$ | ${}\geq2{}$ |
| ------------- | ----------------- | ---------------- | -------- | --------- |
| ${}(0,1){}$   | ${}2{}$           | ${}2{}$          | ✓        | ✓         |
| ${}(0,3){}$   | ${}6{}$           | ${}6{}$          | ✗ sınır  | ✓         |
| ${}(3,0){}$   | ${}6{}$           | ${}3{}$          | ✗ sınır  | ✓         |
| ${}(2,0){}$   | ${}4{}$           | ${}2{}$          | ✓        | ✓         |

> [!note]
> İlk eşitsizlik **kesin** (${}<{}$) olduğu için doğrusu kesikli çizildi. Bu yüzden ${}(0,3){}$ ve ${}(3,0){}$ noktaları çözüm kümesine **dahil değildir**; ${}(0,1){}$ ve ${}(2,0){}$ noktaları kümenin içindedir.

## SINIRSIZ ÇÖZÜM
amaç fonksiyoonunda en iy değeri veren sonsuz değer vardır. Bu çözüme **sınırsız çözüm** denir.
Pratikte sınırsız çözümü olan bir doğrusal programlama problemi ile karşılaşmak imgansızdır karşılaşmanız durumunda formülasyon hatası yapmışsınızdır

Örnek
${}max\space Z=40x_{1}+50x_{2}{}$
$${}4x_{1}+5x_{2}\leq 200\to x_{1}=50,\space x_{2}=40\\x_{2}\leq 25\\6x_{1}+x_{2}\leq 210 \to x_{1}=35,\space x_{2}=70\\x_{1},x_{2}\geq 0{}$$ 

> [!warning] Bu örnekte iki yazım/durum problemi var
> 1. **Kesişim değeri:** ${}6x_{1}+x_{2}\leq210{}$ yazıldığında $x_{2}$-ekseni kesişimi ${}210{}$ olur, notta ${}70{}$ yazıyor. Notun verisine uyan biçim ${}6x_{1}+3x_{2}\leq210 \Leftrightarrow 2x_{1}+x_{2}\leq70{}$'dir; grafikler bu biçimle çizilmiştir.
> 2. **Sınırsızlık:** Bütün kısıtlar ${}\leq{}$ iken uygun bölge **sınırlıdır**, yani sınırsız çözüm oluşmaz. Aşağıda önce yazıldığı hâli, sonra gerçekten sınırsız olan hâli çizilmiştir.

### 1) Yazıldığı hâliyle (bütün kısıtlar ${}\leq{}$) — uygun bölge sınırlı

```tikz
%!tikz libraries=patterns
%!tikz border=4pt
\begin{tikzpicture}[scale=0.6,>=stealth]
	% ---------- uygun bolge ----------
	\fill[pattern=north east lines,pattern color=blue!65]
		(0,0) -- (35,0) -- (25,20) -- (18.75,25) -- (0,25) -- cycle;

	% ---------- eksenler ----------
	\draw[->,thick] (-1,0) -- (38,0) node[above right] {$x_1$};
	\draw[->,thick] (0,-1) -- (0,27) node[above] {$x_2$};
	\foreach \t in {5,10,15,20,25,30,35}
		\draw[thin] (\t,0.3) -- (\t,-0.3);
	\foreach \t in {5,10,15,20,25}
		\draw[thin] (0.3,\t) -- (-0.3,\t);

	% ---------- kisit dogrulari ----------
	\draw[very thick,violet!70!black] (21.5,27) -- (35,0)
		node[pos=0.55,below right,fill=white,inner sep=1.5pt] {$2x_1+x_2=70$};
	\draw[very thick,red!70!black] (16.25,27) -- (38,9.6)
		node[pos=0.35,above,fill=white,inner sep=1.5pt] {$4x_1+5x_2=200$};
	\draw[thick,gray!80!black] (-1,25) -- (38,25)
		node[pos=0.25,above,fill=white,inner sep=1.5pt] {$x_2=25$};

	% ---------- en iyi kenar (Z=2000) ----------
	\draw[line width=2.4pt,green!50!black] (25,20) -- (18.75,25);
	\node[fill=white,inner sep=1.5pt] at (21.9,22.9) {$Z=2000$};

	% ---------- kose noktalari ----------
	\fill[blue!70!black] (35,0) circle (1.8pt);
	\fill[blue!70!black] (25,20) circle (1.8pt);
	\fill[red!70!black] (18.75,25) circle (1.8pt);
	\node[below right,fill=white,inner sep=1pt] at (35,0) {$(35,0)$};
	\node[above right,fill=white,inner sep=1pt] at (25,20) {$(25,20)$};
	\node[above right,fill=white,inner sep=1pt] at (18.75,25) {$(18.75,25)$};
	\node[below right,fill=white,inner sep=1pt] at (0,0) {$O$};
\end{tikzpicture}
```

| köşe noktaları | ${}Z=40x_{1}+50x_{2}{}$ |
| -------------- | ----------------------- |
| ${}(0,0){}$    | ${}0{}$                |
| ${}(35,0){}$   | ${}1400{}$             |
| ${}(25,20){}$  | ${}2000{}$ ← en iyi    |
| ${}(18.75,25){}$ | ${}2000{}$ ← en iyi  |
| ${}(0,25){}$   | ${}1250{}$             |

Dikkat: ${}Z=40x_{1}+50x_{2}=10\,(4x_{1}+5x_{2}){}$ olduğundan **amaç doğrusu** ${}4x_{1}+5x_{2}=200{}$ kısıt doğrusuyla **çakışır**. Bu yüzden tek bir köşe noktası değil, ${}(25,20){}$ ile ${}(18.75,25){}$ arasındaki **kenarın tamamı** en iyidir (çoklu optimal çözüm → 2. özellik).

### 2) Sınırsız çözümün oluştuğu hâl (kısıtlar ${}\geq{}$ olunca)

Kısıtların yönü ${}\leq{}$ yerine ${}\geq{}$ olursa bölge sağa doğru **sınırsız** uzar ve $Z$ istenildiği kadar büyük yapılabilir:

```tikz
%!tikz libraries=patterns
%!tikz border=4pt
\begin{tikzpicture}[scale=0.6,>=stealth]
	% ---------- sinirsiz uygun bolge (saga dogru devam eder) ----------
	\fill[pattern=north east lines,pattern color=blue!65]
		(21.5,27) -- (25,20) -- (38,9.6) -- (38,25) -- (21.5,25) -- cycle;

	% ---------- eksenler ----------
	\draw[->,thick] (-1,0) -- (38,0) node[above right] {$x_1$};
	\draw[->,thick] (0,-1) -- (0,27) node[above] {$x_2$};
	\foreach \t in {5,10,15,20,25,30,35}
		\draw[thin] (\t,0.3) -- (\t,-0.3);
	\foreach \t in {5,10,15,20,25}
		\draw[thin] (0.3,\t) -- (-0.3,\t);

	% ---------- kisit dogrulari ----------
	\draw[very thick,violet!70!black] (21.5,27) -- (35,0)
		node[pos=0.55,below right,fill=white,inner sep=1.5pt] {$2x_1+x_2=70$};
	\draw[very thick,red!70!black] (16.25,27) -- (38,9.6)
		node[pos=0.35,below,fill=white,inner sep=1.5pt] {$4x_1+5x_2=200$};
	\draw[thick,gray!80!black] (-1,25) -- (38,25)
		node[pos=0.25,above,fill=white,inner sep=1.5pt] {$x_2=25$};

	% ---------- Z'nin arttigi yon ----------
	\draw[->,line width=2pt,green!50!black] (26,21.8) -- (36,21.8)
		node[midway,above,fill=white,inner sep=1.5pt] {$Z\to+\infty$};

	% ---------- kose noktalari ----------
	\fill[blue!70!black] (25,20) circle (1.8pt);
	\node[above right,fill=white,inner sep=1pt] at (25,20) {$(25,20)$};
	\node[below right,fill=white,inner sep=1pt] at (0,0) {$O$};
\end{tikzpicture}
```

| sonlu köşe noktaları | ${}Z=40x_{1}+50x_{2}{}$ |
| ------------------- | ----------------------- |
| ${}(25,20){}$       | ${}2000{}$             |
| ${}(22.5,25){}$     | ${}2150{}$             |
| ${}(50,0){}$        | ${}2000{}$             |

Bu tablo bir "en iyi" değer göstermek için değildir: bölge sınırsız olduğu için ${}Z{}$'nin **maksimumu yoktur**.

Bölge $x_{1}$ ekseninde ${}(50,0){}$ noktasından sonra da devam eder; $x_{1}\to\infty$ iken ${}Z=40x_{1}+50x_{2}\to+\infty{}$ olur. Bu yüzden:

- **hiçbir uç nokta en iyi çözüm değildir** (3. özellik),
- sınırsız çözüm "en iyi çözüm" olarak adlandırılmaz (4. özellik).


## DOĞRUSAL PROGRAMLAMA PROBLEMİNİN GEOMETRİK YÖNTEM İLE ÇÖZÜMÜNĞN SONUCUNDA ORTAYA ÇIKAN ÖZELLİKLER
1)Uygun çözümler olduğunda uygun çözüm alanı dışbükeylik özelliğine  sahiptir
2)Z'nin değişmez bir değeri için amaç fonksiyonu en az bir uç noktası en iyi çözümdür. En iyi çözüm tek değilse uçlarda başka en iyi nokta vardır
3)amaç fonksiyonu istenildiği kadar büyük yapılabildiği durum farklıdır. Bu durumda hiçbir uç nokta en iyi değildir
4)sınırsız çözümler en iyi olarak adlandırılmazlar. Çünkü en iyi çözüm Z'nin sonlu değeri olduğunda bulunabilir
örnek:
${}min\space Z=150x_{1}+200x_{2}{}$ 
$${}30x_{1}+50x_{2}\geq 320\to x_{1}=\frac{32}{3},\space x_{2}=\frac{32}{5}\\x_{1}+2x_{2}\leq 12\to x_{1}=12,\space x_{2}=6\\x_{1},x_{2}\geq 0{}$$ 
```tikz
%!tikz libraries=patterns
%!tikz border=4pt
\begin{tikzpicture}[scale=0.9,>=stealth]
	% ---------- uygun (ortak) bolge ----------
	\fill[pattern=north east lines,pattern color=blue!65]
		(10.67,0) -- (12,0) -- (4,4) -- cycle;

	% ---------- eksenler ----------
	\draw[->,thick] (-1,0) -- (13,0) node[above right] {$x_1$};
	\draw[->,thick] (0,-1) -- (0,8) node[above] {$x_2$};
	\foreach \t in {1,2,3,4,5,6,7,8,9,10,11,12}
		\draw[thin] (\t,0.08) -- (\t,-0.08);
	\foreach \t in {1,2,3,4,5,6,7}
		\draw[thin] (0.08,\t) -- (-0.08,\t);

	% ---------- kisit dogrulari ----------
	\draw[very thick,violet!70!black] (0,6.4) -- (10.67,0)
		node[pos=0.75,below right,fill=white,inner sep=1.5pt] {$3x_1+5x_2=32$};
	\draw[very thick,red!70!black] (0,6) -- (12,0)
		node[pos=0.55,below right,fill=white,inner sep=1.5pt] {$x_1+2x_2=12$};

	% ---------- amac fonksiyonu dogrusu (min) ----------
	\draw[very thick,dashed,green!60!black] (0,7) -- (9.33,0)
		node[pos=0.2,above,fill=white,inner sep=1.5pt] {$150x_1+200x_2=1400$};

	% ---------- en iyi (min) nokta ----------
	\fill[green!60!black] (4,4) circle (2pt);
	\node[above right,fill=white,inner sep=1.5pt] at (4,4) {$(4,4)$};

	% ---------- kose noktalari ----------
	\fill[blue!70!black] (10.67,0) circle (1.8pt);
	\fill[blue!70!black] (12,0) circle (1.8pt);
	\node[below,fill=white,inner sep=1pt] at (10.67,0) {$\frac{32}{3}$};
	\node[below,fill=white,inner sep=1pt] at (12,0) {$12$};
	\node[below right,fill=white,inner sep=1pt] at (0,0) {$O$};
\end{tikzpicture}
```

${}30x_{1}+50x_{2}\geq320 \Leftrightarrow 3x_{1}+5x_{2}\geq32{}$ ve ${}x_{1}+2x_{2}\leq12{}$ kısıtlarının ortak bölgesi, ${}x_{1}{}$ ekseninde ${}\left(\frac{32}{3},0\right){}$ ile ${}(12,0){}$ arasında kalan **üçgendir**. Dikkat: ${}x_{2}{}$ ekseninde ${}x_{2}\geq\frac{32}{5}=6{,}4{}$ ile ${}x_{2}\leq6{}$ çeliştiği için bölge $x_{2}$ eksenine hiç değmez.

| köşe noktası | ${}Z=150x_{1}+200x_{2}{}$ |
| ------------ | ------------------------ |
| ${}\left(\frac{32}{3},0\right){}$ | ${}1600{}$ |
| ${}(12,0){}$ | ${}1800{}$ |
| ${}(4,4){}$ | ${}1400{}$ ← **en iyi (min)** |

Amaç doğrusu ${}150x_{1}+200x_{2}=1400{}$ uygun bölgeye yalnızca ${}(4,4){}$ noktasında teğet olduğundan:

${}x_{1}=4,\quad x_{2}=4,\quad Z_{min}=1400{}$
