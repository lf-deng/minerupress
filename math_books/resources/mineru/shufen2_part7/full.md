数学分析

22c

沈超敏计算机科学与技术学院

https://27a0b041.math-books.pages.dev

## 第二十二章 曲面积分

高斯公式与斯托克斯公式都是格林公式的推广

格林公式建立了平面区域上的二重积分与其边界曲线上的第二型曲线积分之间的关系;

高斯公式建立了空间区域上的三重积分与其边界曲面上的第二型曲面积分之间的关系;

斯托克斯公式建立了空间曲面上的第二型曲面积分与其边界曲线上的第二型曲线积分之间的关系.

§3 高斯公式与斯托克斯公式

## 一、高斯公式

## 二、斯托克斯公式

## 高斯公式

## 定理 (22.3)

设空间区域 V 由分片光滑的双侧封闭曲面 S 围成。若函数 P,Q,R 在 V 上连续, 且有一阶连续偏导数, 则

$$
\begin{array}{r l} & {\iiint_ {V} \left(\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}\right) \mathrm{d} x \mathrm{d} y \mathrm{d} z} \\ & {\qquad = \iint_ {S} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R d x \mathrm{d} y,} \end{array}\tag{1}
$$

其中 S 取外侧.

证 下面只证 $\textstyle \int \int _ { V } { \frac { \partial R } { \partial z } }$ dx dy $\mathrm { d } z = \textstyle \int \int _ { S } R \mathrm { d } x \ \mathrm { d } y$ . 读者可类似证明其余两式:

$$
\begin{array}{r} \iiint_ {V} \frac {\partial P}{\partial x} \mathrm{d} x \mathrm{d} y \mathrm{d} z = \iint_ {S} P \mathrm{d} y \mathrm{d} z, \\ \iiint_ {V} \frac {\partial Q}{\partial y} \mathrm{d} x \mathrm{d} y \mathrm{d} z = \iint_ {S} Q \mathrm{d} z \mathrm{d} x. \end{array}
$$

这些结果相加便得到高斯公式 (1).

先设 V 是一个 xy 型区域, 即其边界曲面 S 由曲面

$$
S _ {1}: z = z _ {1} (x, y), (x, y) \in D _ {(x y)},
$$

$$
S _ {2}: z = z _ {2} (x, y), (x, y) \in D _ {(x y)},
$$

及垂直于 $D _ { ( x y ) }$ 的柱面 $S _ { 3 }$ 组成 (图 22-7), 其中

$$
z _ {1} (x, y) \leq z _ {2} (x, y).
$$

于是按三重积分的计算方法, 有

$$
\iiint_ {V} \frac {\partial \boldsymbol {R}}{\partial z} \mathrm{d} x \mathrm{d} y \mathrm{d} z = \iint_ {D _ {(x y)}} \mathrm{d} x \mathrm{d} y \int_ {z _ {1} (x, y)} ^ {z _ {2} (x, y)} \frac {\partial \boldsymbol {R}}{\partial z} \mathrm{d} z
$$

![](images/8e1d3935ff3ebb53fc473c52e8cbca34fc23d050a734356dc4eaa30bbcf09288.jpg)  
图22-7

$$
\begin{array}{l} = \iint_ {D _ {(x y)}} (R (x, y, (z _ {2} (x, y)) - R (x, y, z _ {1} (x, y))) \mathrm{d} x \mathrm{d} y \\ = \iint_ {D _ {(x y)}} R (x, y, (z _ {2} (x, y)) \mathrm{d} x \mathrm{d} y \\ \qquad - \iint_ {D _ {(x y)}} R (x, y, (z _ {1} (x, y)) \mathrm{d} x \mathrm{d} y \\ = \iint_ {S _ {2}} R (x, y, z) \mathrm{d} x \mathrm{d} y - \iint_ {S _ {1}} R (x, y, z) \mathrm{d} x \mathrm{d} y \\ = \iint_ {S _ {2}} R (x, y, z) \mathrm{d} x \mathrm{d} y + \iint_ {S _ {1} ^ {-}} R (x, y, z) \mathrm{d} x \mathrm{d} y, \end{array}
$$

其中 $S _ { 1 } , S _ { 2 }$ 都取上侧. 又由于 $S _ { 3 }$ 在 $x y$ 平面上投影面积为零, 所以 $\begin{array} { r } { \iint _ { S _ { 3 } } R ( x , y , z ) \mathrm { d } x \ \mathrm { d } y = 0 } \end{array}$

## 从而得到

$$
\begin{array}{c} \iiint_ {V} \frac {\partial R}{\partial z} \mathrm{d} x \mathrm{d} y \mathrm{d} z = \iint_ {S _ {2}} R \mathrm{d} x \mathrm{d} y + \iint_ {S _ {1} ^ {-}} R \mathrm{d} x \mathrm{d} y + \iint_ {S _ {3}} R \mathrm{d} x \mathrm{d} y \\ = \iint_ {S} R \mathrm{d} x \mathrm{d} y. \end{array}
$$

对于不是 xy 型区域的情形, 一般可用有限个光滑曲面将它分割成若干个 xy 型区域来讨论.

例 (1)

利用 Gauss 公式，计算

$$
I = \iint_ {S} y (x - z) \mathrm{d} y \mathrm{d} z + x ^ {2} \mathrm{d} z \mathrm{d} x + (y ^ {2} + z x) \mathrm{d} x \mathrm{d} y,
$$

其中 S 是边长为 a 的正立方体表面并取外侧.

解 应用高斯公式,

$$
\begin{array}{l} I = \iiint_ {V} \left[ \frac {\partial}{\partial x} (y (x - z)) + \frac {\partial}{\partial y} \left(x ^ {2}\right) + \frac {\partial}{\partial z} \left(y ^ {2} + x z\right) \right] \mathrm{d} x \mathrm{d} y \mathrm{d} z \\ = \iiint_ {V} (y + x) \mathrm{d} x \mathrm{d} y \mathrm{d} z = \int_ {0} ^ {a} \mathrm{d} z \int_ {0} ^ {a} \mathrm{d} y \int_ {0} ^ {a} (y + x) \mathrm{d} x \\ = a \int_ {0} ^ {a} \left(a y + \frac {1}{2} a ^ {2}\right) \mathrm{d} y = a ^ {4}. \end{array}
$$

注 若在高斯公式中 $P = x , Q = y , R = z ,$ 则有

$$
\iint_ {S} x \mathrm{d} y \mathrm{d} z + y \mathrm{d} z \mathrm{d} x + z \mathrm{d} x \mathrm{d} y = \iiint_ {V} (1 + 1 + 1) \mathrm{d} x \mathrm{d} y \mathrm{d} z.
$$

于是得到应用第二型曲面积分计算空间区域 V 的体积的公式:

$$
\Delta V = \frac {1}{3} \iint_ {S _ {1}} x \mathrm{d} y \mathrm{d} z + y \mathrm{d} z \mathrm{d} x + z \mathrm{d} x \mathrm{d} y.
$$

例 (2)

计算

$$
\iint_ {S} y (x - z) \mathrm{d} y \mathrm{d} z + x ^ {2} \mathrm{d} z \mathrm{d} x + (y ^ {2} + x z) \mathrm{d} x \mathrm{d} y,
$$

其中 S 为曲面 $z = 5 - x ^ { 2 } - y ^ { 2 } \pm z \ge 1$ 的部分, 并取上侧.

解 由于曲面不是封闭的, 不能直接应用高斯公式. 为了能使用高斯公式以方便计算, 可补一块平面 $S _ { 1 } : x ^ { 2 } + y ^ { 2 } \leq 4 , z = 1$ , 并取下侧, 则 $S \cup S _ { 1 }$ 构成一封闭曲面. 于是

$$
\iint_ {S \cup S _ {1}} y (x - z) \mathrm{d} y \mathrm{d} z + x ^ {2} \mathrm{d} z \mathrm{d} x + \left(y ^ {2} + x z\right) \mathrm{d} x \mathrm{d} y
$$

而

$$
\begin{array}{l} {= \iiint_ {V} (x + y) \mathrm{d} x \mathrm{d} y \mathrm{d} z} \\ {= \int_ {0} ^ {2 \pi} \mathrm{d} \theta \int_ {0} ^ {2} \mathrm{d} r \int_ {1} ^ {5 - r ^ {2}} (r \cos \theta + r \sin \theta) r \mathrm{d} z = 0.} \end{array}
$$

因此

$$
\begin{array}{c} \iint_ {S _ {1}} y (x - z) \mathrm{d} y \mathrm{d} z + x ^ {2} \mathrm{d} x \mathrm{d} z + \left(y ^ {2} + x z\right) \mathrm{d} x \mathrm{d} y \\ = - \iint_ {D} \left(y ^ {2} + x\right) \mathrm{d} x \mathrm{d} y = - 4 \pi . \end{array}
$$

$$
\iint_ {S} y (x - z) \mathrm{d} y \mathrm{d} z + x ^ {2} \mathrm{d} z \mathrm{d} x + \left(y ^ {2} + x z\right) \mathrm{d} x \mathrm{d} y = 4 \pi .
$$

例 (3)

证明电学中的高斯定理:

$\pmb q$ $\scriptstyle { \vec { E } }$ 向外穿过任何包含 $q$ 在其内部的光滑封闭曲$S$ 的电通量都等于 $4 \pi q .$

证 以 $q$ 为球心作一半径充分小的球面 $S _ { 1 }$ , 使 $S _ { 1 }$ 全部落在 $\pmb { S }$ 所包含的区域内部, 并将坐标原点取在 $\pmb q$ 处. 由电学知识, 在点 $M ( x , y , z )$ 处的电场强度为

$$
\vec {E} = \frac {q}{r ^ {3}} (x \mathbf {i} + y \mathbf {j} + z \mathbf {k})
$$

设 $\begin{array} { r } { P ( x , y , z ) = \frac { q x } { r ^ { 3 } } , Q ( x , y , z ) = \frac { q y } { r ^ { 3 } } , R ( x , y , z ) = \frac { q z } { r ^ { 3 } } } \end{array}$ , 其中 $r = \sqrt { x ^ { 2 } + y ^ { 2 } + z ^ { 2 } }$ . 易验证 (参见图 22-8)

$$
\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z} = 0
$$

所以穿过 $S _ { 1 }$ 的电通量为

$$
\begin{array}{c} \frac {q}{a ^ {3}} \iint_ {S _ {1}} x \mathrm{d} y \mathrm{d} z + y \mathrm{d} z \mathrm{d} x + z \mathrm{d} x \mathrm{d} y \\ = 3 \cdot \frac {q}{a ^ {3}} \iiint_ {V} \mathrm{d} x \mathrm{d} y \mathrm{d} z = 4 \pi q, \end{array}
$$

其中 $S _ { 1 }$ 取外侧, $V$ 是 $S _ { 1 }$ 包围的半径为 $a$ 的球体.

![](images/d961c5ed53674372728d67f6aa67d430f0d5e24fd9dbf7f4c92e5adc66393996.jpg)  
图22-8

在 S 与 $S _ { 1 }$ 所围的空间区域 Ω 上应用高斯公式，其边界的外测是 S 的外侧和 S 的内侧. 因为

$$
\begin{array}{c} \iint_ {S} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R \mathrm{d} x \mathrm{d} y - \iint_ {S _ {1}} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R \mathrm{d} x \mathrm{d} y \\ = \iiint_ {\Omega} \left(\frac {\partial P}{\partial x} + \frac {\partial Q}{\partial y} + \frac {\partial R}{\partial z}\right) \mathrm{d} x \mathrm{d} y \mathrm{d} z = 0, \end{array}
$$

所以穿过 S 的电通量为

$$
\begin{array}{l} \iint_ {S} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R \mathrm{d} x \mathrm{d} y \\ = \iint_ {S _ {1}} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R \mathrm{d} x \mathrm{d} y = 4 \pi q. \end{array}
$$

## 斯托克斯公式

先对双侧曲面 S 的侧与其边界曲线 L 的方向作如下规定:

设有人站在 S 上指定的一侧, 若沿 L 行走, 指定的侧总在人的左方，则人前进的方向为边界线 L 的正向;

若沿 L 行走, 指定的侧总在人的右方, 则人前进的方向为边界线 L 的负向.

这个规定也称为右手法则.

![](images/8013430d03a17b8110b0f61fa07394f419634d7be3e4eab948645b9a0bcd83f4.jpg)

![](images/859d20230401275a44e3b3cab5b887bcc3d44776b1af53078bb64b86eb47c390.jpg)  
图22-9

## 定理 (22.4)

设光滑曲面 S 的边界 L 是按段光滑的连续曲线. 若函数 $P , Q , R$ 在 S ( 连同 L ) 上连续,且有一阶连续偏导数, 则有斯托克斯公式如下:

$$
\begin{array}{r l} & {\iint_ {S} \left(\frac {\partial \pmb {R}}{\partial y} - \frac {\partial Q}{\partial z}\right) d y d z + \left(\frac {\partial \mathcal {P}}{\partial z} - \frac {\partial \pmb {R}}{\partial x}\right) d z d x + \left(\frac {\partial Q}{\partial x} - \frac {\partial \pmb {P}}{\partial y}\right) d x d y} \\ & {\qquad = \int_ {L} P d x + Q d y + R d z} \end{array}\tag{2}
$$

其中 S 的侧与 L 的方向按右手法则确定.

证 先证

$$
\iint_ {S} \frac {\partial P}{\partial z} \mathrm{d} z \mathrm{d} x - \frac {\partial P}{\partial y} \mathrm{d} x \mathrm{d} y = \int_ {L} P \mathrm{d} x\tag{3}
$$

其中曲面 S 由方程 $z = z ( x , y )$ 确定，它的正侧法线方向数为 $( - z _ { x } , - z _ { y } , 1 )$ , 方向余弦为$( \cos \alpha , \cos \beta , \cos \gamma )$ , 所以

$$
\frac {\partial z}{\partial x} = - \frac {\cos \alpha}{\cos \gamma}, \quad \frac {\partial z}{\partial y} = - \frac {\cos \beta}{\cos \gamma}.
$$

若 S 在 xy 平面上的投影为区域 $D _ { ( x y ) } , L$ 在 xy 平面上的投影为曲线 Γ. 现由第二型曲线积分定义及格林公式有

因为

所以

$$
\begin{array}{c} \int_ {L} P (x, y, z) \mathrm{d} x = \int_ {\Gamma} P (x, y, z (x, y)) \mathrm{d} x \\ = - \iint_ {D _ {(x)}} \frac {\partial}{\partial y} P (x, y, z (x, y)) \mathrm{d} x \mathrm{d} y. \end{array}
$$

$$
\begin{array}{l} \frac {\partial}{\partial y} P (x, y, z (x, y)) = \frac {\partial P}{\partial y} + \frac {\partial P}{\partial z} \cdot \frac {\partial z}{\partial y} \\ - \iint_ {D _ {(x)})} \frac {\partial}{\partial y} P (x, y, z (x, y)) \mathrm{d} x \mathrm{d} y \\ = - \iiint_ {S} \left(\frac {\partial P}{\partial y} + \frac {\partial P}{\partial z} \cdot \frac {\partial z}{\partial y}\right) \mathrm{d} x \mathrm{d} y. \end{array}
$$

由于 $\begin{array} { r } { \frac { \partial z } { \partial y } = - \frac { \cos \beta } { \cos \gamma } , } \end{array}$ , 从而

$$
\begin{array}{r l} & {- \iint_ {S} \left(\frac {\partial P}{\partial y} + \frac {\partial P}{\partial z} \cdot \frac {\partial z}{\partial y}\right) \mathrm{d} x \mathrm{d} y = - \iint_ {S} \left(\frac {\partial P}{\partial y} - \frac {\partial P}{\partial z} \cdot \frac {\cos \beta}{\cos \gamma}\right) \mathrm{d} x \mathrm{d} y} \\ & {\qquad = - \iint_ {S} \left(\frac {\partial P}{\partial y} \cos \gamma - \frac {\partial P}{\partial z} \cos \beta\right) \frac {\mathbf {d} x \mathrm{d} y}{\cos \gamma}} \\ & {\qquad = - \iint_ {S} \left(\frac {\partial P}{\partial y} \cos \gamma - \frac {\partial P}{\partial z} \cos \beta\right) \mathrm{d} S} \\ & {\qquad = \iint_ {S} \frac {\partial P}{\partial z} d z d x - \frac {\partial P}{\partial y} d x d y} \end{array}
$$

综合上述结果, 便得到所要证明的 (3) 式. 当曲面 S 表示为 $x = x ( y , z ) , y = y ( z , x )$ 时, 同样可证

$$
\iint_ {S} \frac {\partial Q}{\partial x} \mathrm{d} x \mathrm{d} y - \frac {\partial Q}{\partial z} \mathrm{d} y \mathrm{d} z = \int_ {L} Q \mathrm{d} y\tag{4}
$$

$$
\iint_ {S} \frac {\partial \boldsymbol {R}}{\partial y} \mathrm{d} y \mathrm{d} z - \frac {\partial \boldsymbol {R}}{\partial x} \mathrm{d} z \mathrm{d} x = \int_ {L} R \mathrm{d} z\tag{5}
$$

将 (3), (4), (5) 三式相加, 即得公式 (2).

如果 S 不能以 $z = z ( x , y )$ 的形式给出, 则可用一些光滑曲线把 S 分割为若干小块, 使每一小块能用这种形式来表示. 因而这时 (2) 式也能成立.

为了便于记忆, 斯托克斯公式也常写成如下形式:

$$
\iint_ {S} \left| \begin{array}{c c c} \mathrm{d} y \mathrm{d} z & \mathrm{d} z \mathrm{d} x & \mathrm{d} x \mathrm{d} y \\ \frac {\partial}{\partial x} & \frac {\partial}{\partial y} & \frac {\partial}{\partial z} \\ P & Q & R \end{array} \right| = \int_ {L} P \mathrm{d} x + Q \mathrm{d} y + R \mathrm{d} z.
$$

例 (4)

计算 $\begin{array} { r } { \int _ { L } ( 2 y + z ) \mathrm { d } x + ( x - z ) \mathrm { d } y + ( y - z ) \mathrm { d } z } \end{array}$ , 其中 L 为平面 $x + y + z = 1$ 与各坐标面的交线, 取图 22-10 所示的方向.

![](images/0cc59ca1f2d016eea0bf80d98a0df448a31fdc2e8df26360f3f929c987a75a92.jpg)  
图22-10

## 解 应用斯托克斯公式推得:

$$
\begin{array}{l} \int_ {L} (2 y + z) d x + (x - z) d y + (y - x) d z \\ = \iint_ {S} (1 + 1) d y d z + (1 + 1) d z d x + (1 - 2) d x d y \\ = \iint_ {S} 2 d y d z + 2 d z d x - d x d y = 1 + 1 - \frac {1}{2} = \frac {3}{2} \end{array}
$$

区域 V 称为单连通的, 如果 V 内任一封闭曲线皆可不经过 V 以外的点而连续收缩于属于V 的一点. 例如: 两同心球面所界定的区域仍是单连通的; 而形如车胎状的环形区域则是非单连通的.

注 上述之单连通, 又称为“按曲面单连通”其意义是: 对于 V 内任一封闭曲线 L, 均能以L 为边界, 围起一个位于 V 中的曲面.

与平面曲线积分相仿, 空间曲线积分与路线的无关性也有下面相应的定理.

## 定理 (22.5)

$\Omega \subset \mathrm { R ^ { 3 } }$ 为空间单连通区域. 若函数 P, Q, R 在 Ω 上连续, 且有一阶连续偏导数, 则以下

(i) 对于 Ω 内任一按段光滑的封闭曲线 L 有

$$
\int_ {L} P \mathrm{d} x + Q \mathrm{d} y + R \mathrm{d} z = 0;
$$

(ii) 对于 Ω 内任一按段光滑的封闭曲线 L, 曲线积分

$$
\int_ {L} P \mathrm{d} x + Q \mathrm{d} y + R \mathrm{d} z
$$

## 与路线无关;

## 定理 (22.5)

(iii) $P { \mathrm { ~ d } } x + Q { \mathrm { ~ d } } y + R { \mathrm { ~ d } } z$ 是 Ω 内某一函数 u 的全微分, 即

$$
\mathrm{d} u = P \mathrm{d} x + Q \mathrm{d} y + R \mathrm{d} z
$$

(iv) $\begin{array} { r } { \frac { \partial P } { \partial y } = \frac { \partial Q } { \partial x } , \frac { \partial Q } { \partial z } = \frac { \partial R } { \partial y } , \frac { \partial R } { \partial x } = \frac { \partial P } { \partial z } } \end{array}$ 在 Ω 内处处成立.

这个定理的证明与定理 21.12 相仿, 这里不重复了.

例 (5)

验证曲线积分

$$
\int_ {L} (y + z) d x + (z + x) d y + (x + y) d z
$$

与路线无关, 并求被积表达式的原函数 $u ( x , y , z )$ .

(6)

解 对于

$$
P = y + z, Q = z + x,
$$

$$
R = x + y,
$$

显然有

$$
\frac {\partial \boldsymbol {P}}{\partial \boldsymbol {y}} = \frac {\partial \boldsymbol {Q}}{\partial \boldsymbol {x}} = \frac {\partial \boldsymbol {Q}}{\partial z} = \frac {\partial \boldsymbol {R}}{\partial \boldsymbol {y}} = \frac {\partial \boldsymbol {R}}{\partial \boldsymbol {x}} = \frac {\partial \boldsymbol {P}}{\partial z} = 1,
$$

所以曲线积分与路线无关. 现在求原函数:

$$
u (x, y, z) = \int_ {M _ {0} M} (y + z) \mathrm{d} x + (z + x) \mathrm{d} y + (x + y) \mathrm{d} z.
$$

取 $M _ { 0 } M$ 如图 22-11, 从 $M _ { 0 }$ 沿平行于 x 轴的直线到

![](images/5d367e6b6a246374e0bcae6dbc250ba2c98b6248e153cc42d50dafc6f55c5669.jpg)  
图22-11

$M _ { 1 } \left( x , y _ { 0 } , z _ { 0 } \right)$ ,再沿平行于y 轴的直线到 $M _ { 2 } \left( x , y , z _ { 0 } \right)$ ,最后沿平行于z 轴的直线到 $M ( x , y , z )$ 于是

$$
\begin{array}{r l} & u (x, y, z) = \int_ {x _ {0}} ^ {x} (y _ {0} + z _ {0}) \mathrm{d} s + \int_ {y _ {0}} ^ {y} (z _ {0} + x) \mathrm{d} t + \int_ {z _ {0}} ^ {z} (x + y) \mathrm{d} r \\ & \qquad = (y _ {0} + z _ {0}) (x - x _ {0}) + (z _ {0} + x) (y - y _ {0}) + (x + y) (z - z _ {0}) = x y + x z + y z + c, \end{array}
$$

其中 $c = - \left( x _ { 0 } y _ { 0 } + x _ { 0 } z _ { 0 } + y _ { 0 } z _ { 0 } \right)$ 是一个常数.

若取 $M _ { 0 }$ 为原点, 则得 $c = 0$

若取 $M _ { 0 }$ 为任意点, 则 c 为一任意常数.

作业P. 2821 单3 单428 / 28