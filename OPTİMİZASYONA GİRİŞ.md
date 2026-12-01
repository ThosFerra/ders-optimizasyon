## OPTİMİZASYON NEDİR VE NASIL MODELLENİR

**Optimizasyon**, günlük yaşamda karşılaşılacak herhangi bir problemin matematiksel yollarla en iyi çözümünü elde etmek olarak tanımlanabilir.

Optimizasyonun genel yapısı şu şekilde ifade edilebilir:

$$
\begin{aligned}
Z &= F(x) && (1) \\
g(x) &\leq b_i && (2) \\
x &\in D
\end{aligned}
$$

Burada **(1)** amaç fonksiyonu, **(2)** ise kısıtları gösterir.

- (1) ve (2) doğrusal olduğunda **doğrusal programlama** denir.
- (1) ve (2)'den herhangi biri doğrusal değilse **doğrusal olmayan programlama** denir.
- Tanım kümesi $D$ **tamsayı kümesi** ise bu programlamaya **tam sayılı programlama** denir.

### 1) Standart Biçim

$$
\begin{aligned}
\max (\min) \quad & Z = \sum_{j=1}^{n} c_j x_j \\
\text{s.t.} \quad & \sum_{j=1}^{n} a_{ij} x_j = b_i, \quad i = 1, 2, \dots, m \\
& x_j \geq 0
\end{aligned}
$$

Buradaki $a_{ij}$ girdi (teknoloji) katsayıları, $x_j$ karar değişkenleri (üretim miktarları) ve $b_i$ ise $i$. kısıtın sağ yan değeridir (ihtiyaçlar).

### 2) Yasal Biçim

$$
\begin{aligned}
\max \quad & Z = \sum_{j=1}^{n} c_j x_j \\
\text{s.t.} \quad & \sum_{j=1}^{n} a_{ij} x_j \leq b_i, \quad i = 1, 2, \dots, m \\
& x_j \geq 0
\end{aligned}
$$

$$
\begin{aligned}
\min \quad & Z = \sum_{j=1}^{n} c_j x_j \\
\text{s.t.} \quad & \sum_{j=1}^{n} a_{ij} x_j \geq b_i, \quad i = 1, 2, \dots, m \\
& x_j \geq 0
\end{aligned}
$$

### 3) Genel Biçim

$$
\begin{aligned}
\max (\min) \quad & Z = \sum_{j=1}^{n} c_j x_j && (1) \\
\text{s.t.} \quad & \sum_{j=1}^{n} a_{ij} x_j \; (\leq,\; =,\; \geq) \; b_i, \quad i = 1, 2, \dots, m && (2) \\
& x_j \geq 0 && (3)
\end{aligned}
$$

Amaç fonksiyonunu en iyileyecek şekilde bilinmeyenlerin bulunması problemine **optimizasyon problemi** denir. $x_j$'ler yalnızca (2)'yi sağlıyorsa **kabul edilebilir çözüm**; hem (2)'yi hem de (3)'ü aynı anda sağlarsa **uygun (fizibil) çözüm**; (2)'yi ve (3)'ü sağladığı gibi amaç fonksiyonunda da en iyi değeri veriyorsa bu çözüme **en iyi (optimal) çözüm** denir.

Genel biçim, açık (terim terim) yazımıyla şu şekildedir:

$$
\begin{aligned}
\max (\min) \quad & Z = c_1 x_1 + c_2 x_2 + \dots + c_n x_n \\
a_{11} x_1 + a_{12} x_2 + \dots + a_{1n} x_n &\; (\leq,\, =,\, \geq) \; b_1 \\
a_{21} x_1 + a_{22} x_2 + \dots + a_{2n} x_n &\; (\leq,\, =,\, \geq) \; b_2 \\
&\;\; \vdots \\
a_{m1} x_1 + a_{m2} x_2 + \dots + a_{mn} x_n &\; (\leq,\, =,\, \geq) \; b_m \\
x_1,\; x_2,\; \dots,\; x_n &\geq 0
\end{aligned}
$$

Katsayı matrisleri:

$$
\underline{C} = \begin{bmatrix} c_1 & c_2 & \dots & c_n \end{bmatrix}_{1 \times n}, \quad
\underline{X} = \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}_{n \times 1}, \quad
A = \begin{bmatrix} a_{11} & \dots & a_{1n} \\ \vdots & \ddots & \vdots \\ a_{m1} & \dots & a_{mn} \end{bmatrix}_{m \times n}, \quad
\underline{b} = \begin{bmatrix} b_1 \\ \vdots \\ b_m \end{bmatrix}_{m \times 1}
$$

**Matris formu:**

$$
\begin{aligned}
\max (\min) \quad & Z = \underline{C} \, \underline{X} \\
\text{s.t.} \quad & A \, \underline{X} \; (\leq,\, =,\, \geq) \; \underline{b} \\
& \underline{X} \geq 0
\end{aligned}
$$

**Örnek:** Bir imalatçı, A ve B olmak üzere iki farklı modelde karton katlama makinesi almak istiyor. Model A dakikada 30 kutu katlıyor ve 1 kişinin yardımını istiyor. Model B dakikada 50 kutu katlıyor ve 2 kişinin yardımını istiyor. İmalatçı, dakikada **en az** 320 kutunun katlanmasını ve katlama işlemi için 12 kişiden fazlasını veremeyeceğini belirtiyor. Model A'nın gideri 150 br, Model B'nin gideri ise 200 br'dir. İmalatçı, gideri en küçük olacak şekilde her tipten makinadan kaç tane almalıdır?

|              | Model A     | Model B     | Kısıt             |
| ------------ | ----------- | ----------- | ----------------- |
| Katlama hızı | 30 kutu/dk  | 50 kutu/dk  | En az 320 kutu/dk |
| İşgücü       | 1 kişi      | 2 kişi      | En fazla 12 kişi  |
| Gider        | 150 br      | 200 br      | En küçük olacak   |

**Karar değişkenleri:**

- $x_1$: A makinesinden satın alınacak miktar
- $x_2$: B makinesinden satın alınacak miktar

**Model:**

$$
\begin{aligned}
\min \quad & Z = 150 \space x_1\space + 200 x_2 \\
\text{s.t.} \quad & 30 x_1 + 50 x_2 \geq 320 \\
& x_1 + 2 x_2 \leq 12 \\
& x_1,\; x_2 \geq 0
\end{aligned}
$$

**Matris gösterimi:**

$$
\underline{X} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}, \quad
\underline{C} = \begin{bmatrix} 150 & 200 \end{bmatrix}, \quad
A = \begin{bmatrix} 30 & 50 \\ 1 & 2 \end{bmatrix}, \quad
\underline{b} = \begin{bmatrix} 320 \\ 12 \end{bmatrix}
$$

## ÇÖZÜMSÜZ ÖRNEKLER

**Örnek 1:** Bir motor firmasının iki tane imalat fabrikası ve iki tane de montaj fabrikası mevcuttur. İmalat fabrikalarının aylık kapasitesi sırasıyla 100 ve 110 birimdir. İmalat fabrikalarında üretilen motorlar montaj fabrikalarına gönderilmektedir. Her bir imalat fabrikasından her bir montaj fabrikasına bir adet motorun nakliye maliyeti aşağıdaki gibidir:

|                   | Montaj Fab. $m_1$ | Montaj Fab. $m_2$ |
| ----------------- | ----------------- | ----------------- |
| İmalat Fab. $i_1$ | 100               | 60                |
| İmalat Fab. $i_2$ | 120               | 70                |

Her bir ay için Fabrika $m_1$ 80, Fabrika $m_2$ 70 motor talep etmektedir. Nakliye masrafını minimum yapacak şekilde her bir imalat fabrikasından montaj fabrikalarına gönderilmesi gereken motor sayısını bulunuz.

**Örnek 2:** Bir firmanın 3 farklı şehirde paketleme fabrikaları vardır. Bu fabrikalardan elde edilen ürünler 4 şehirde satışa sunulmaktadır. Paketlerin taşıma giderlerinin minimum olabilmesi için hangi fabrikalardan hangi şehre ne kadar ürün gönderilmesi gerektiği araştırılmaktadır. Tablolardan yararlanarak doğrusal programlama problemini formüle ediniz.

|                     | Fab. A | Fab. B | Fab. C | Sunum  |
| ------------------- | ------ | ------ | ------ | ------ |
| Yıllık paket sayısı | 40000  | 50000  | 35000  | 125000 |

|                     | Şehir 1 | Şehir 2 | Şehir 3 | Şehir 4 |
| ------------------- | ------- | ------- | ------- | ------- |
| Şehirlerin ihtiyacı | 35000   | 20000   | 25000   | 45000   |

|        | Şehir 1 | Şehir 2 | Şehir 3 | Şehir 4 |
| ------ | ------- | ------- | ------- | ------- |
| Fab. 1 | 1       | 7,5     | 8,5     | 11      |
| Fab. 2 | 7,5     | 4,5     | 3       | 7,5     |
| Fab. 3 | 10      | 6,5     | 10      | 6       |

*Not: Toplam arz (125000) = toplam talep (125000), yani problem dengelidir.*
