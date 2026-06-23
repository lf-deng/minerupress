数学分析

22b

沈超敏计算机科学与技术学院

https://27a0b041.math-books.pages.dev

## 第二十二章 曲面积分

## §2. 第二型曲面积分

第二型曲面积分的典型物理背景是计算流体从曲面一侧流向另一侧的流量.

与第二型曲线积分相类似, 第二型曲面积分与曲面所取的方向有关, 这就需要先定义“曲面的侧”.

1 曲面的侧

2 第二型曲面积分的概念

3 第二型曲面积分的计算

4 两类曲面积分的联系

## 曲面的侧

设连通曲面 S 上到处都有连续变动的切平面 (或法线), 曲面在其上每一点处的法线有两个方向：当取定其中一个指向为正方向时，另一个指向就是负方向.

又设 M 为 S 上任一点, L 为 S 上任一经过点 M , 且不超出 S 边界的闭曲线. 当 S 上的动点 M 从 M 出发沿 L 连续移动一周而回到 M 时，如果有如下特征：出发时 M 与 M取相同的法线方向，而回来时仍保持原来的法线方向不变，则称该曲面 S 是 双侧的. 否则，若 M 由某一点 M 出发，沿 S 上某一封闭曲线回到 M 时，其法线方向与出发时的方向相反，则称 S 是 单侧曲面.

我们通常遇到的曲面大多是双侧曲面. 单侧曲面的一个典型例子是默比乌斯 (Möbius) 带.

它的构造方法如下: 取一矩形长纸条 ABCD(如图 22- 4( a) ), 将其 一端扭转 $ 1 8 0 ^ { \circ }$ 后与另一端粘合在一起 (即让 A 与 C 重合，B 与 D 重合，如图 22-4(b) 所示).

![](images/827462cc5b92411a88fdb18ce480f4597cc1d3fa6a8131b3ad2ec38a0c214c7a.jpg)  
(a)

![](images/58c9ba987c8285ab80a6473d16970f4ed837bde735894a13eca3c0cd4204cd6b.jpg)  
(b)  
图22-4

![](images/570c56579e513d51bc4e241421313093b2f0cfa3b545f39fa0ea4efff8a84ab0.jpg)

![](images/ddc26987d5bf760ec3c5ad108eef88e23f8b02f9ac28613bff5d2b6c6d50be48.jpg)  
默比乌斯(Möbius,A.F.1790—1868,德国）

通常由 z = z(x, y) 所表示的曲面都是双侧曲面，其法线方向与 z 轴正向的夹角成锐角的一侧称为上侧，另一侧称为下侧.

当 S 为封闭曲面时，法线方向朝外的一侧称为外侧，另一侧称为内侧. 习惯上把上侧作为正侧，下侧作为负侧；又把封闭曲面的外侧作为正侧，内侧作为负侧.

## 第二型曲面积分的概念

先考察一个计算流量的问题.

## 设某流体以流速

$$
\vec {\nu} = P (x, y, z) \mathrm{i} + Q (x, y, z) \mathrm{j} + R (x, y, z) \mathrm{k}
$$

从曲面 S 的负侧流向正侧 (图 22-5), 其中 P, Q, R 为所讨论范围上的连续函数，求在单位时间内流过曲面 S 的总流量 E

![](images/fa7283da5bfc17c8287145e19f81994a820766693bb3e6f7078ae9c046d5f1b9.jpg)  
图22-5

设在 S 上任一点 $( x , y , z )$ 处的正向单位法向量为

$$
\vec {n} = (\cos \alpha , \cos \beta , \cos \gamma)
$$

这里 $\alpha , \beta , \gamma$ 都是 $x , y , z$ 的函数. 则单位时间内流经小曲面块 $S _ { i }$ 的流量

$$
\begin{array}{r l} & {\Phi_ {i} \approx \vec {\nu} (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \cdot \vec {n} (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i}} \\ & {\qquad = [ P (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \cos \alpha_ {i} + Q (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \cos \beta_ {i} + R (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \cos \gamma_ {i} ] \Delta S _ {i}} \end{array}
$$

其中 $M _ { i } ( \xi _ { i } , \eta _ { i } , \zeta _ { i } ) \in S _ { i }$ 是任意取定的一点；

$\vec { n } _ { i } = \left( \cos \alpha _ { i } , \cos \beta _ { i } , \cos \gamma _ { i } \right)$ 是点 $M _ { i }$ 处的单位法向量；

$\Delta S _ { i } \cos \alpha _ { i } , \Delta S _ { i } \cos \beta _ { i } , \Delta S _ { i } \cos \gamma _ { i }$ 分别是 $S _ { i }$ 在坐标面 $y z , z x , x y$ 上投影区域的近似面积，分别记作 $\Delta S _ { i ( y z ) } , \Delta S _ { i ( z x ) } , \Delta S _ { i ( x y ) }$

于是单位时间内由 $S _ { i }$ 的负侧流向正侧的流量 $\Phi _ { i }$ 也就近似等于

$$
P (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (y z)} + Q (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (z x)} + R (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (x y)}.
$$

所以，单位时间内由 S 的负侧流向正侧的总流量

$$
\begin{array}{r l} & {\Phi = \sum_ {i = 1} ^ {n} \Phi_ {i}} \\ & {\quad = \lim _ {\| T \| \to 0} \sum_ {i = 1} ^ {n} \Big [ P (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (y z)} + Q (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (z x)} + R (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (x y)} \Big ]} \end{array}
$$

这种与曲面的侧有关的和式极限就是所要讨论的第二型曲面积分.

## 定义 (1)

$P , Q , R$ 为定义在双侧曲面 S 上的函数。对 S 作分割 T, 它把 S 分为 $S _ { 1 } , S _ { 2 } , \cdots , S _ { n }$ ，分

$$
\| T \| = \max _ {1 \leq i \leq n} \{S _ {i} \text {的直径} \}
$$

$\Delta S _ { i ( y z ) } , \Delta S _ { i ( z x ) } , \Delta S _ { i ( x y ) }$ 分别表示 $S _ { i }$ 在三个坐标面上的投影区域的面积, 它们的符号由 $S _ { i }$ 的方向来确定：

$$
\Delta \boldsymbol {S} _ {i (x y)} \left\{ \begin{array}{l l} {{\geq \mathbf {0},}} & {{\boldsymbol {S} _ {i} \mathrm{取上侧},}} \\ {{\leq \mathbf {0},}} & {{\boldsymbol {S} _ {i} \mathrm{取下侧};}} \end{array} \right.
$$

$$
\Delta \boldsymbol {S} _ {i (y z)} \left\{ \begin{array}{l l} {{\geq \mathbf {0},}} & {{\boldsymbol {S} _ {i} \mathrm{取前侧},}} \\ {{\leq \mathbf {0},}} & {{\boldsymbol {S} _ {i} \mathrm{取后侧};}} \end{array} \right.
$$

$$
\Delta \boldsymbol {S} _ {i (z x)} \left\{ \begin{array}{l l} {{\geq \mathbf {0},}} & {{\boldsymbol {S} _ {i}   \text {取右侧},}} \\ {{\leq \mathbf {0},}} & {{\boldsymbol {S} _ {i}   \text {取左侧};}} \end{array} \right.
$$

定义 (1)

∀(ξ<sub>i</sub>, η<sub>i</sub>, ζ<sub>i</sub>) ∈ S<sub>i</sub>, i = 1, 2, · · · , n 若

$$
I = \lim _ {\| T \| \rightarrow 0} \sum_ {i = 1} ^ {n} P (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (y z)} + \lim _ {\| T \| \rightarrow 0} \sum_ {i = 1} ^ {n} Q (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (x y)} + \lim _ {\| T \| \rightarrow 0} \sum_ {i = 1} ^ {n} R (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (x y)}
$$

中的三个极限都存在, 且与分割 T 和点 $( \xi _ { i } , \eta _ { i } , \zeta _ { i } )$ 的选取无关，则称此极限 I 为向量函数

$$
\vec {F} = P (x, y, z) \mathrm{i} + Q (x, y, z) \mathrm{j} + R (x, y, z) \mathrm{k}
$$

在曲面 S 所指定一侧上的第二型曲面积分, 记作

$$
\iint_ {S} P (x, y, z) \mathrm{d} y \mathrm{d} z + Q (x, y, z) \mathrm{d} z \mathrm{d} x + R (x, y, z) \mathrm{d} x \mathrm{d} y = I\tag{1}
$$

或

$$
\iint_ {S} P (x, y, z) \mathrm{d} y \mathrm{d} z + \iint_ {S} Q (x, y, z) \mathrm{d} z \mathrm{d} x + \iint_ {S} R (x, y, z) \mathrm{d} x \mathrm{d} y = I
$$

据此定义, 某流体以速度 $\vec { \nu } = ( P , Q , R )$ 从曲面 S 的负侧流向正侧的总流量即为

$$
Q = \iint_ {S} P (x, y, z) \mathrm{d} y \mathrm{d} z + Q (x, y, z) \mathrm{d} z \mathrm{d} x + R (x, y, z) \mathrm{d} x \mathrm{d} y
$$

又如, 若空间中的磁场强度为

$$
\vec {E} = (P (x, y, z), Q (x, y, z), R (x, y, z))
$$

则按指定方向穿过曲面 S 的磁通量 (磁力线总数) 为

$$
H = \iint_ {S} P (x, y, z) \mathrm{d} y \mathrm{d} z + Q (x, y, z) \mathrm{d} z \mathrm{d} x + R (x, y, z) \mathrm{d} x \mathrm{d} y
$$

若以 $S ^ { - }$ 表示曲面 S 的另一侧, 由定义易知

$$
\iint_ {S ^ {-}} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R \mathrm{d} x \mathrm{d} y = - \iint_ {S} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R \mathrm{d} x \mathrm{d} y
$$

第二型曲面积分有类似于第二型曲线积分的性质:

1. 若 $\begin{array} { r } { \int \int P _ { i } \mathrm { d } y \mathrm { d } z + Q _ { i } \mathrm { d } z \mathrm { d } x + R _ { i } \mathrm { d } x \mathrm { d } y ( i = 1 , 2 , \cdot \cdot \cdot , k ) } \end{array}$ 存在，则有

$$
\iint_ {S} (\sum_ {i = 1} ^ {k} c _ {i} P _ {i}) \mathrm{d} y \mathrm{d} z + (\sum_ {i = 1} ^ {k} c _ {i} Q _ {i}) \mathrm{d} z \mathrm{d} x + (\sum_ {i = 1} ^ {k} c _ {i} R _ {i}) \mathrm{d} x \mathrm{d} y = \sum_ {i = 1} ^ {k} c _ {i} \iint_ {S _ {i}} P _ {i} \mathrm{d} y \mathrm{d} z + Q _ {i} \mathrm{d} z \mathrm{d} x + R _ {i} \mathrm{d} x \mathrm{d} y
$$

其中 $c _ { i } ( i = 1 , 2 , \cdot \cdot \cdot k )$ 是常数

2.若曲面 S 是由两两无公共内点的曲面 $S _ { 1 } , S _ { 2 } , \cdots , S _ { k }$ 所组成，则有

$$
\iint_ {S} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R \mathrm{d} x \mathrm{d} y = \sum_ {i = 1} ^ {k} \iint_ {S _ {i}} P \mathrm{d} y \mathrm{d} z + Q \mathrm{d} z \mathrm{d} x + R \mathrm{d} x \mathrm{d} y
$$

## 第二型曲面积分的计算

定理 (22.2)

设 $R ( x , y , z )$ 是定义在光滑曲面 $S : z = z ( x , y ) , ( x , y ) \in D _ { ( x y ) }$ 上的连续函数, 以 S 的上侧为正侧 (这时 S 的法线方向与 z 轴正向成锐角), 则有

$$
\iint_ {S} R (x, y, z) \mathrm{d} x \mathrm{d} y = \iint_ {D _ {(x y)}} R (x, y, z (x, y)) \mathrm{d} x \mathrm{d} y\tag{2}
$$

证

由第二型曲面积分的定义,

$$
\begin{array}{r l} \iint_ {S} R (x, y, z) d x d y & = \lim _ {\| T \| \to 0} \sum_ {i = 1} ^ {n} R (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (x y)} \\ & = \lim _ {d \to 0} \sum_ {i = 1} ^ {n} R (\xi_ {i}, \eta_ {i}, z (\xi_ {i}, \eta_ {i})) \Delta S _ {i (x y)}, \end{array}
$$

这里 $d = \operatorname* { m a x } \bigg \{ S _ { i ( x y ) }$ 的直径<sup>o</sup>

显然有

$$
\| T \| = \max \left\{S _ {i} \text {的直径} \right\}\rightarrow 0 \Rightarrow d \rightarrow 0
$$

由于 R 在 S 上连续, z 在 $D _ { ( x y ) }$ 上连续 (曲面光滑), 根据复合函数的连续性, $R ( x , y , z ( x , y ) )$ 在 $D _ { ( x y ) }$ 上也连续。

由二重积分的定义，

$$
\iint_ {D _ {(x y)}} R (x, y, z (x, y)) \mathrm{d} x \mathrm{d} y = \lim _ {d \to 0} \sum_ {i = 1} ^ {n} R (\xi_ {i}, \eta_ {i}, z (\xi_ {i}, \eta_ {i})) \Delta S _ {i (x y)}
$$

所以

$$
\iint_ {S} R (x, y, z) \mathrm{d} x \mathrm{d} y = \iint_ {D _ {(x, y)}} R (x, y, z (x, y)) \mathrm{d} x \mathrm{d} y
$$

类似地, 当 $P ( x , y , z )$ 在光滑曲面

$$
S: x = x (y, z), (y, z) \in D _ {(y z)}
$$

上连续时，有

$$
\iint_ {S} P (x, y, z) \mathrm{d} y \mathrm{d} z = \iint_ {D _ {(y z)}} P (x (y, z), y, z) \mathrm{d} y \mathrm{d} z\tag{3}
$$

这里 S 是取法线方向与 x 轴的正向成锐角的那一侧为正侧。

当 $Q ( x , y , z )$ 在光滑曲面

$$
S: y = y (z, x), (z, x) \in D _ {(z x)}
$$

上连续时，有

$$
\iint_ {S} Q (x, y, z) \mathrm{d} z \mathrm{d} x = \iint_ {D _ {z x}} Q (x, y (z, x), z) \mathrm{d} z \mathrm{d} x\tag{4}
$$

这里 S 是取法线方向与 y 轴的正向成锐角的那一侧为正侧。

<table><tr><td>例(1)</td></tr><tr><td>计算 $\iint_{S} xyz \, dx \, dy$ </td></tr><tr><td>其中 S 是球面  $x^{2} + y^{2} + z^{2} = 1$  在  $x \geq 0, y \geq 0$  部分并取球面的外侧 (图 22-6)</td></tr></table>

![](images/2d07f7f2f1d94fdd45fdde2d01a680872d551c80a76f4ddef7ed931b3e2a1954.jpg)  
图22-6

解 曲面 S 在第一、五卦限部分的方程分别为

$$
\begin{array}{l} S _ {1}: z _ {1} = \sqrt {1 - x ^ {2} - y ^ {2}} \\ S _ {2}: z _ {2} = - \sqrt {1 - x ^ {2} - y ^ {2}} \end{array}
$$

它们在 $x y$ 平面上的投影区域都是单位圆在第一象限部分。因积分是沿 $S _ { 1 }$ 的上侧和 $S _ { 2 }$ 的下侧进行，故

$$
\begin{array}{l} \iint_ {S} x y z d x d y = \iint_ {S _ {1}} x y z d x d y + \iint_ {S _ {2}} x y z d x d y \\ = \iint_ {D _ {(x y)}} x y \sqrt {1 - x ^ {2} - y ^ {2}} d x d y - \iint_ {D _ {(x y)}} \left(- x y \sqrt {1 - x ^ {2} - y ^ {2}}\right) d x d y \\ = 2 \iint_ {D _ {(x y)}} x y \sqrt {1 - x ^ {2} - y ^ {2}} d x d y \\ = 2 \int_ {0} ^ {\frac {\pi}{2}} \mathrm{d} \theta \int_ {0} ^ {1} r ^ {3} \cos \theta \sin \theta \sqrt {1 - r ^ {2}} \mathrm{d} r = \frac {2}{1 5} \end{array}
$$

例 (2)

计算

$$
\iint_ {S} \frac {\mathrm{e} ^ {\sqrt {y}}}{\sqrt {x ^ {2} + z ^ {2}}} \mathrm{d} z \mathrm{d} x
$$

其中 S 是由曲面 $y = x ^ { 2 } + z ^ { 2 }$ 与 $y = 1 , y = 2$ 所围立体表面的外侧。

解 曲面 $S = S _ { 1 } \cup S _ { 2 } \cup S _ { 3 }$ , 其中

$S _ { 1 } = \Bigl \{ ( x , y ) \Bigl | x ^ { 2 } + z ^ { 2 } \le 1 , y = 1 \Bigr \}$ ，取左侧

其投影为 $D _ { 1 } : x ^ { 2 } + z ^ { 2 } \leq 1$

$S _ { 2 } = \Bigl \{ ( x , y ) \Bigl | x ^ { 2 } + z ^ { 2 } \le 2 , y = 2 \Bigr \}$ ，取右侧

其投影为 $D _ { 2 } : x ^ { 2 } + z ^ { 2 } \leq 2$

$S _ { 3 } = \Bigl \{ ( x , y ) \Bigl | y = x ^ { 2 } + z ^ { 2 } , 1 \le y \le 2 \Bigr \}$ ，取左侧

其投影为 $D _ { 3 } : 1 \leq x ^ { 2 } + z ^ { 2 } \leq 2$

$$
\begin{array}{l} I _ {1} = \iint_ {S _ {1}} \frac {\mathrm{e} ^ {\sqrt {y}}}{\sqrt {x ^ {2} + z ^ {2}}} \mathrm{d} z \mathrm{d} x = - \iint_ {D _ {1}} \frac {\mathrm{e}}{\sqrt {x ^ {2} + z ^ {2}}} \mathrm{d} z \mathrm{d} x \\ = - \mathrm{e} \int_ {0} ^ {2 \pi} \mathrm{d} \theta \int_ {0} ^ {1} \frac {1}{r} r \mathrm{d} r = - 2 \mathrm{e} \pi . \end{array}
$$

取左侧,

$$
\begin{array}{c} I _ {2} = \iint_ {S _ {2}} \frac {\mathrm{e} ^ {\sqrt {y}}}{\sqrt {x ^ {2} + z ^ {2}}} \mathrm{d} z \mathrm{d} x = \iint_ {D _ {2}} \frac {\mathrm{e} ^ {\sqrt {2}}}{\sqrt {x ^ {2} + z ^ {2}}} \mathrm{d} z \mathrm{d} x \\ = \mathrm{e} ^ {\sqrt {2}} \int_ {0} ^ {2 \pi} \mathrm{d} \theta \int_ {0} ^ {\sqrt {2}} \frac {1}{r} r \mathrm{d} r = 2 \sqrt {2} \mathrm{e} ^ {\sqrt {2}} \pi \end{array}
$$

取右侧,

$$
\begin{array}{r l} & I _ {3} = \iint_ {S _ {3}} \frac {\mathrm{e} ^ {\sqrt {y}}}{\sqrt {x ^ {2} + z ^ {2}}} \mathrm{d} z \mathrm{d} x = - \iint_ {D _ {3}} \frac {\mathrm{e} ^ {\sqrt {x ^ {2} + z ^ {2}}}}{\sqrt {x ^ {2} + z ^ {2}}} \mathrm{d} z \mathrm{d} x \\ & \qquad = - \int_ {0} ^ {2 \pi} \mathrm{d} \theta \int_ {1} ^ {\sqrt {2}} \frac {\mathrm{e} ^ {r}}{r} r \mathrm{d} r = - 2 (\mathrm{e} ^ {\sqrt {2}} - \mathrm{e}) \pi \end{array}
$$

取左侧,

因此

$$
\begin{array}{r l} \iint_ {S} \frac {\mathrm{e} ^ {\sqrt {y}}}{\sqrt {x ^ {2} + z ^ {2}}} \mathrm{d} z \mathrm{d} x & = I _ {1} + I _ {2} + I _ {3} \\ & = - 2 \mathrm{e} \pi + 2 \sqrt {2} \mathrm{e} ^ {\sqrt {2}} \pi - 2 (\mathrm{e} ^ {\sqrt {2}} - \mathrm{e}) \pi \\ & = 2 (\sqrt {2} - 1) \mathrm{e} ^ {\sqrt {2}} \pi . \end{array}
$$

如果光滑曲面 S 由参数方程给出:

若在 D 上各点它们的函数行列式

$$
S: \left\{ \begin{array}{l} x = x (u, v), \\ y = y (u, v), \quad (u, v) \in D \\ z = z (u, v), \end{array} \right.
$$

不同时为零，则分别有

$$
\frac {\partial (y , z)}{\partial (u , v)}, \frac {\partial (z , x)}{\partial (u , v)}, \frac {\partial (x , y)}{\partial (u , v)}
$$

$$
\iint_ {S} P \mathrm{d} y \mathrm{d} z = \pm \iint_ {D} P (x (u, v), y (u, v), z (u, v)) \frac {\partial (y , z)}{\partial (u , v)} \mathrm{d} u \mathrm{d} v\tag{5}
$$

$$
\iint_ {S} Q \mathrm{d} z \mathrm{d} x = \pm \iint_ {D} Q (x (u, v), y (u, v), z (u, v)) \frac {\partial (z , x)}{\partial (u , v)} \mathrm{d} u \mathrm{d} v\tag{6}
$$

$$
\iint_ {S} R \mathrm{d} z \mathrm{d} x = \pm \iint_ {D} R (x (u, v), y (u, v), z (u, v)) \frac {\partial (x , y)}{\partial (u , v)} \mathrm{d} u \mathrm{d} v\tag{7}
$$

注

(5),(6),(7) 三式前的正负号分别对应 S 的两个侧,

特别当 uv 平面的正方向对应于曲面 S 所选定的正向一侧时, 式前取正号, 否则取负号

例 (3)

计算

$$
\iint_ {S} x ^ {3} \mathrm{d} y \mathrm{d} z\tag{0.1}
$$

其中 S 为椭球面 $\begin{array} { r } { \frac { x ^ { 2 } } { a ^ { 2 } } + \frac { y ^ { 2 } } { b ^ { 2 } } + \frac { z ^ { 2 } } { c ^ { 2 } } = 1 } \end{array}$ 的上半部分, 并取外侧

解 把曲面表示为参数方程:

$$
x = a \sin \varphi \cos \theta , y = b \sin \varphi \sin \theta , z = c \cos \varphi (0 \leq \varphi \leq \frac {\pi}{2}, 0 \leq \theta \leq 2 \pi)
$$

由 (5) 式有

$$
\iint_ {S} x ^ {3} \mathrm{d} y \mathrm{d} z = \pm \iint_ {D _ {(\varphi \theta)}} a ^ {3} \sin^ {3} \varphi \cos^ {3} \theta \cdot A \mathrm{d} \varphi \mathrm{d} \theta\tag{8}
$$

其中

$$
A = \frac {\partial (y , z)}{\partial (\varphi , \theta)} = \left| \begin{array}{c c} b \cos \varphi \sin \theta & b \sin \varphi \cos \theta \\ - c \sin \varphi & 0 \end{array} \right| = b c \sin^ {2} \varphi \cos \theta
$$

积分是在 S 的正侧进行。由上述的注, (8) 式右端取正号，即

$$
\begin{array}{r l} & {\iint_ {S} x ^ {3} \mathrm{d} y \mathrm{d} z = \iint_ {D _ {(\varphi \theta)}} a ^ {3} \sin^ {3} \varphi \cos^ {3} \theta \cdot b c \sin^ {2} \varphi \cos \theta \mathrm{d} \varphi \mathrm{d} \theta} \\ & {\qquad = a ^ {3} b c \int_ {0} ^ {\frac {\pi}{2}} \sin^ {5} \varphi \mathrm{d} \varphi \int_ {0} ^ {2 \pi} \cos^ {4} \theta \mathrm{d} \theta} \\ & {\qquad = \frac {2}{5} \pi a ^ {3} b c} \end{array}
$$

## 两类曲面积分的联系

与曲线积分一样，当曲面的侧确定之后，可以建立两种类型曲面积分的联系。

设 S 为光滑曲面, 并以上侧为正侧, R 为 S 上的连续函数, 曲面积分在 S 的正侧进行。因而有

$$
\iint_ {S} R (x, y, z) \mathrm{d} x \mathrm{d} y = \lim _ {\| T \| \to 0} \sum_ {i = 1} ^ {n} R (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (x y)}\tag{9}
$$

由曲面面积公式（第二十一章 §6）

$$
\Delta S _ {i} = \iint_ {S _ {i (x y)}} \frac {1}{\cos \gamma} \mathrm{d} x \mathrm{d} y
$$

其中 $\gamma$ 是曲面 $S _ { i }$ 的法线方向与 z 轴正向的交角，它是定义在 $S _ { i } ( x y )$ 上的函数。因为积分沿曲面正侧进行，所以 γ 是锐角. 又由 S 是光滑的，所以 cosγ 在闭域 $S _ { i ( x y ) }$ 上连续.

应用中值定理，在 $S _ { i ( x y ) }$ 内必存在一点，使这点的法线方向与 z 轴正向的夹角 $\gamma _ { \mathrm { i } }$ 满足等式

$$
\Delta S _ {i} = \frac {1}{\cos \gamma_ {i} ^ {*}} \Delta S _ {i (x y)}
$$

或

$$
\Delta \mathbf {S} _ {i (x y)} = \cos \gamma_ {i} ^ {*} \cdot \Delta \mathbf {S} _ {i}
$$

于是

$$
R (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i (x y)} = R (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \cos \gamma_ {i} ^ {*} \Delta S _ {i}\tag{10}
$$

现以 $\cos \gamma _ { i }$ 表示曲面 $S _ { i }$ 在点 $( x _ { i } , y _ { i } , z _ { i } )$ 的法线方向与 z 轴正向夹角的余弦，则由 $\cos \gamma$ 的连续性，可推得当 $\lVert \boldsymbol { T } \rVert \to 0$ 时，(10) 式右端极限存在。因此由 (9) 式得到

$$
\iint_ {S} R (x, y, z) \mathrm{d} x \mathrm{d} y = \iint_ {S} R (x, y, z) \cos \gamma \mathrm{d} S\tag{11}
$$

注意: 当改变曲面的侧向时，左边积分改变符号, 右边积分中角 γ 改为 $\gamma \pm \pi$ , 因而 $\cos \gamma$ 也改变符号，所以右边积分也相应改变了符号。

同理可证：

$$
\iint_ {S} P (x, y, z) \mathrm{d} y \mathrm{d} z = \iint_ {S} P (x, y, z) \cos \alpha \mathrm{d} S\tag{12}
$$

$$
\iint_ {S} Q (x, y, z) \mathrm{d} z \mathrm{d} x = \iint_ {S} Q (x, y, z) \cos \beta \mathrm{d} S\tag{13}
$$

其中 $\alpha , \beta$ 分别是 S 上的法线方向与 x 轴正向和与 y 轴正向的夹角。

一般地，有

$$
\begin{array}{l} \iint_ {S} P (x, y, z) \mathrm{d} y \mathrm{d} z + Q (x, y, z) \mathrm{d} z \mathrm{d} x + R (x, y, z) \mathrm{d} x \mathrm{d} y \\ = \iint_ {S} [ P (x, y, z) \cos \alpha + Q (x, y, z) \cos \beta + R (x, y, z) \cos \gamma ] \mathrm{d} S \end{array}\tag{14}
$$

这样, 在确定了余弦函数 cos α, cos β, cos γ 之后，由 (11),(12),(13),(14) 式便建立了两种不同类型曲面积分的联系。

注 当曲面由 $z = z ( x , y ) , ( x , y ) \in D _ { ( x y ) }$ 表示，且取上侧时， $\mathrm { d } S = \sqrt { 1 + z _ { x } ^ { 2 } + z _ { y } ^ { 2 } } \mathrm { d } x \mathrm { d } y$

$$
\cos \alpha = \frac {- z _ {x}}{\sqrt {1 + z _ {x} ^ {2} + z _ {y} ^ {2}}}, \quad \cos \beta = \frac {- z _ {y}}{\sqrt {1 + z _ {x} ^ {2} + z _ {y} ^ {2}}}, \quad \cos \gamma = \frac {1}{\sqrt {1 + z _ {x} ^ {2} + z _ {y} ^ {2}}}
$$

因此

$$
\begin{array}{c} \iint_ {S} P (x, y, z) \mathrm{d} y \mathrm{d} z + Q (x, y, z) \mathrm{d} z \mathrm{d} x + R (x, y, z) \mathrm{d} x \mathrm{d} y \\ = \iint_ {D _ {(x y)}} [ P (x, y, z) (- z _ {x}) + Q (x, y, z) (- z _ {y}) + R (x, y, z) ] \mathrm{d} x \mathrm{d} y \end{array}
$$

上式避免了同一曲面要向三坐标平面作投影, 从而使计算得到简化。

例 (4)

计算

$$
\iint_ {S} y (x - z) \mathrm{d} y \mathrm{d} z + x ^ {2} \mathrm{d} z \mathrm{d} x + (y ^ {2} + x z) \mathrm{d} x \mathrm{d} y
$$

其中 S 为 $z = 5 - x ^ { 2 } - y ^ { 2 } , z \geq 1$ 的部分，并取上侧

解

$$
D _ {(x y)}: x ^ {2} + y ^ {2} \leq 4; - z _ {x} = 2 x, - z _ {y} = 2 y
$$

$$
\begin{array}{l} \iint_ {S} y (x - z) \mathrm{d} y \mathrm{d} z + x ^ {2} \mathrm{d} z \mathrm{d} x + (y ^ {2} + x z) \mathrm{d} x \mathrm{d} y \\ = \iint_ {D _ {(x y)}} \left[ y (x - (5 - x ^ {2} - y ^ {2})) (2 x) + x ^ {2} (2 y) + y ^ {2} + x z \right] \mathrm{d} x \mathrm{d} y \\ = \iint_ {D _ {(x y)}} y ^ {2} \mathrm{d} x \mathrm{d} y = \int_ {0} ^ {2 \pi} \mathrm{d} \theta \int_ {0} ^ {2} r ^ {3} \sin^ {2} \theta \mathrm{d} r = 4 \pi \end{array}
$$

上面第二步计算后得到 $\begin{array} { r } { \iint \ y ^ { 2 } \mathbf { d } x \mathbf { d } y } \end{array}$ , 是利用了积分区域的对称性和被积函数的奇偶性，$D _ { ( x y ) }$ 除了这一项外，其他各积分项全都等于零。