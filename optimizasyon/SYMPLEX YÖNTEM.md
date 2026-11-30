**Tanım**: symplex yöntem herhangi bir doğrusal programlama problemini sınırlı adım sonunda tam olarak çözen yada sınırsız çözüm olduğunu belirten yinelemeli bir işlemdir. Simplex yöntem herhangi bir uç noktadan en iyi uç noktaya adım adım yaklaşır. Her adımda en iyi uç noktaya daha yakın olan bir uç nokta seçilir.

## doğrusal programlama probleminin standart biçimi
${}X_{j}{}$ çözüm kümesinin symplex yöntemle bulunabilmesi için matematiksel modeli verilen doğrusal programlama probleminin önce standartlaştırılması gerekir. Bir doğrusal programlama probleminin matematiksel olarak genel biçimi;
$${}(1)\qquad max\space(min)\sum_{j=i}^{n} c_{j}x_{j}(?)\\(2)\qquad\sum_{j=i}^{n} a_{ij}X_{j}\space[\leq,=,\geq]\space bi\qquad i=1,2,\dots,m{}$$
Genel biçiminde verilen matematiksel modelle eşitsizlik kısımları eşitlik haline getirilecek şekilde düzenlenir
$${}(1)\qquad max\space (min)\sum_{j=i}^{n} c_{j}x_{j}\\(2)\qquad \sum_{j=i}^{n} a_{ij}x_{j}=bi \qquad i=1,2,\dots,m\\(3)\qquad X_{j}\geq 0{}$$
**standart biçime dönüştürme işleminde;**
1-) Tüm kısıtlar eşşitlik biçimindedir ve sağ taraftaki b'ler negatif değildir
2-) Tüm değişkenler negatif değildir.
3-) Amaç fonksiyonu (max) yada (min) biçimindedir.
${}\implies{}$ standart biçime dönüştürme işlemi **"gevşek"** ve **"fazla"** değişkenlerin tanımlanması ile yapılır.

**a-) "K" kısıtlayıcı (${}\leq{}$ ) olsun.**
$${}\sum_{j=i}^{n} a_{ij}X_{j}\leq b_{K}{}$$
bu kısıtla "${}X_{n+k}\geq 0{}$ " değişkeni eklendiğinde;
$${}\sum_{j=i}^{n}a_{Kj}X_{j}+X_{n+K}=bk\to\text{gevşek değişkendir}{}$$
**b-)l. kısıtlayıcı (${}\geq{}$ );**
$${}\sum_{j=1}^{n} a_{lj}x_{j}-X_{n+l}=bl\\X_{n+l}\geq 0{}$$
burada "${}X_{n+l}{}$ " fazla değişkendir.

**NOT**: Problemde ${}l{}$ değeri negatif olan bir kısıt ${}\left( \sum_{j=1}^{n}a_{ij}X_{j}\leq-bi \right){}$varsa her iki taraf eksi ile çarpılır  ${}\left( -\sum_{j=1}^{n}a_{ij}X_{j}\geq bi \right){}$ durumuna getirilir.

**NOT:** Eşitlik halindeki problemlerin kısıtları aynı şekilde kalır 

**NOT:** Kısıtlara gevşek ve fazla değişken eklenerek elde edildiğinde amaç fonksiyonunun değişmemesi gerekir . Bunun için bu değişkenlere ilişkin "${}c_{j}{}$ " değerlerinin sıfır olduğu varsayılır.
Gevşek ve fazla değişkenlerin değerleri kullanılmayan kapasite ve hammadde miktarının gösterir.

**Örnek:**
$${}max\space Z = 4x_{1}+3x_{2}\\2x_{1}-3x_{2}\geq-6\implies -2x_{1}+3x_{2}\leq 6
\\x_{1}+7x_{2}\geq 4\implies x_{1} 7x_{2} -x_{4} =4 \\x_{1}+x_{2}=3\\x_{1},x_{2}\geq 0{}$$
Gerekli adımlar uygulansın:
$${}-2x_{1}+3x_{2}+x_{3}= 6\\x_{1}+7x_{2}-x_{4}\geq 4 \qquad \text{buradaki}\space x_{3}\space \text{gevşek değişken}\space x_{4} \space \text{ise fazla değişkendir}\\x_{1}+x_{2}=3\\ x_{1},x_{2},x_{3},x_{4}\geq 0{}$$
sonuç olarak doğrusal programlama problemimiz şu hale gelir:
$${}maxZ=4x_{1}+3x_{2}+0x_{3}+0x_{4}\\A=\begin{bmatrix}
-2 & 3 & 1 & 0 \\ 1 & 7 & 0 & -1 \\ 1 & 1 & 0 & 0
\end{bmatrix}\qquad B=\begin{bmatrix}
6\\4\\3
\end{bmatrix}\qquad C=\begin{bmatrix}
4 & 3 & 0 & 0
\end{bmatrix}{}$$
**Not:** En büyükleme problemi en küçükleme problemine 
$${}max \space \sum_{j=1}^{n} c_{j}X_{j}=min\space \sum_{j=1}^{n} -c_{j}X_{j}{}$$
olarak dönüştürülür
