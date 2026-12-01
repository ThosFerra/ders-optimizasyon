'n' bilinmeyenli 'm' tane ${}(n>m){}$ eş anlı doğrusal denklem sistemi ${}A_{x}=b{}$ verilsin. A'dan herhangi ${}mxm{}$ boyutlu bir B matrisi seçilir ve geeri kalan ${}n-m{}$ değişkene D verilirse bu sistem eşitliklerinin çözümü temel çözüm adını alır. 0'dan farklı olan ${}m{}$ değişken ise temel değişkenler olarak adlandırılır ve ${}x_{B}=B^{-1}.b{}$ ile bulunur. Geri kalan ${}n-m{}$ değişken temel olmayan değişkendir.

${}x_{B}>0{}$ ise temel uygun çözümdür
${}x_{B}{}$'nin en az bir ögesi 0 ise ${}x_{B}{}$ bozulmuş temel uygun çözüm adını alır. Temel çözüm sayısı n değişken m kısıt olmak üzere ${}\begin{pmatrix}n\\ m\end{pmatrix}=\frac{n!}{m!\space n-m!}{}$ eşittir yada küçüktür 

**örnek:** standart hale getirerek tüm olası çözümleri bulunuz.
$${}maxZ=2x_{1}+x_{2}\to maxZ=2x_{1}+x_{2}+0x_{3}+0x_{4}\\x_{1}+x_{2}\leq 6 \to x_{1}+x_{2}+x_{3}=6\\x_{2}\leq 3\to x_{2}+x_{4}=3\\x_{1},x_{2}\geq 0\to x_{1},x_{2},x_{3},x_{4}\geq 0{}$$

$${}A=\begin{bmatrix}
1 & 1 & 1 & 0\\0 & 1 & 0 & 1
\end{bmatrix} \qquad \begin{pmatrix}
n\\m
\end{pmatrix}\begin{bmatrix}
4\\2
\end{bmatrix}=\frac{4.3}{2.1}=6\\ \\ C=\begin{bmatrix}
2 & 1 & 0 & 0 
\end{bmatrix}\qquad  \text{6 tane çözümü vardır}\\ b=\begin{bmatrix}
6\\3
\end{bmatrix}{}$$
$${}(1) \qquad B=\begin{bmatrix}
a_{1} & a_{2}
\end{bmatrix}=\begin{bmatrix}
1 & 1 \\0 & 1
\end{bmatrix}\\ x_{B}=\begin{bmatrix}
x_{1}\\x_{2}
\end{bmatrix}\\N=\begin{bmatrix}
a_{3} & a_{4}
\end{bmatrix}\qquad X_{N}=\begin{bmatrix}
x_{3}\\x_{4}
\end{bmatrix}\\ B^{-1}\begin{bmatrix}
1 & -1\\0 & 1
\end{bmatrix}\\x_{B}=B^{-1}.b=\begin{bmatrix}
1 & -1 \\ 0 & 1 
\end{bmatrix}.\begin{bmatrix}
6\\3
\end{bmatrix}=\begin{bmatrix}
3\\3
\end{bmatrix} \implies x_{B}>0\space \text{temel uygun çözümdür}{}$$

$${}(2) \qquad B=\begin{bmatrix}
a_{1} & a_{3}
\end{bmatrix}=\begin{bmatrix}
1 & 1 \\0 & 0
\end{bmatrix}\\ x_{B}=\begin{bmatrix}
x_{1}\\x_{3}
\end{bmatrix}\\N=\begin{bmatrix}
a_{2} & a_{4}
\end{bmatrix}\qquad X_{N}=\begin{bmatrix}
x_{2}\\x_{4}
\end{bmatrix}\\ B^{-1}\space \text{yoktur bu yüzden temel uygun çözüm yoktur}{}$$

$$
{}(3) \qquad B=\begin{bmatrix}
a_{1} & a_{4}
\end{bmatrix}\\ x_{B}=\begin{bmatrix}
x_{1}\\x_{4}
\end{bmatrix}\\N=\begin{bmatrix}
a_{2} & a_{3}
\end{bmatrix}\qquad X_{N}=\begin{bmatrix}
x_{2}\\x_{3}
\end{bmatrix}\\ B^{-1}\begin{bmatrix}
1 & 0\\0 & 1
\end{bmatrix}\\x_{B}=B^{-1}.b=\begin{bmatrix}
1 & 0 \\ 0 & 1 
\end{bmatrix}.\begin{bmatrix}
6\\3
\end{bmatrix}=\begin{bmatrix}
3\\3
\end{bmatrix} \implies x_{B}>0\space \text{temel uygun çözümdür}{}
$$

$$
(4)\qquad B=\begin{bmatrix}
a_{2} & a_{3}
\end{bmatrix}\\
B^{-1}=\begin{bmatrix}
0 & 1\\1 & -1
\end{bmatrix}.\begin{bmatrix}
6\\3
\end{bmatrix}=\begin{bmatrix}
3\\3
\end{bmatrix}\implies  x_{B}>0\space \text{temel uygun çözümdür}
$$


$$
(5)\qquad B=\begin{bmatrix}
a_{2} & a_{4}
\end{bmatrix}\\
B^{-1}=\begin{bmatrix}
1 & 0\\-1 & 1
\end{bmatrix}.\begin{bmatrix}
6\\3
\end{bmatrix}=\begin{bmatrix}
+6\\-3
\end{bmatrix}\implies  x_{B}<0\space \text{bozulmuş deney} 
$$

$$
(6)\qquad B=\begin{bmatrix}
a_{3} & a_{4}
\end{bmatrix}\\
B^{-1}=\begin{bmatrix}
1 & 0\\0 & 1
\end{bmatrix}.\begin{bmatrix}
6\\3
\end{bmatrix}=\begin{bmatrix}
6\\3
\end{bmatrix}\implies  x_{B}>0\space \text{temel uygun çözümdür}
$$

$$
1-\begin{bmatrix}
x_{1}\\x_{2}
\end{bmatrix}=\begin{bmatrix}
3\\3
\end{bmatrix}\implies 9
\\2-\begin{bmatrix}
x_{1}\\x_{4}
\end{bmatrix}=\begin{bmatrix}
6\\3
\end{bmatrix}\implies 12\star \\
3-\begin{bmatrix}
x_{1}\\x_{3}
\end{bmatrix}=\begin{bmatrix}
3\\3
\end{bmatrix}\implies 3\\ 
4-\begin{bmatrix}
x_{3}\\x_{4}
\end{bmatrix}=\begin{bmatrix}
6\\3
\end{bmatrix}\implies 0
$$
