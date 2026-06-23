数学分析

22a

沈超敏计算机科学与技术学院

https://27a0b041.math-books.pages.dev

## 第二十二章 曲面积分

## §1. 第一型曲面积分

第一型曲面积分的典型物理背景是求物质曲面的质量.

由于定积分、重积分、第一型曲线积分与第一型曲面积分它们同属“黎曼积分”，因此具有相同实质的性质。

1 第一型曲面积分的概念

2 第一型曲面积分的计算

## 第一型曲面积分的概念

类似第一型曲线积分，当质量分布在某一曲面块 S, 且密度函数 $\rho ( x , y , z )$ 在 S 上连续时，曲面块 S 的质量为极限

$$
\lim _ {\| T \| \to 0} \sum_ {i = 1} ^ {n} \rho (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i}\tag{1}
$$

其中 $T = \{ S _ { 1 } , S _ { 2 } , \ldots , S _ { n } \}$ 为曲面块的分割， $\Delta S _ { i }$ 表示小曲面块 $S _ { i }$ 的面积， $( \xi _ { i } , \eta _ { i } , \zeta _ { i } )$ 为 $S _ { i }$ 中任意一点， $\lVert \boldsymbol { T } \rVert$ 为分割 T 的细度，即为诸 $S _ { i }$ 中的最大直径。

## 第一型曲面积分

## 定义 (1)

设 S 是空间中可求面积的曲面， $f ( x , y , z )$ 为定义在 S 上的函数。对曲面 S 作分割 T, 它把S 分成 n 个小曲面块 $S _ { i } \left( i = 1 , 2 , \cdots , n \right)$ ，以 $\Delta S _ { i }$ 记小曲面块 $S _ { i }$ 的面积，分割 T 的细度$\| \pmb { T } \| = \operatorname* { m a x } _ { 1 < i < n } \{ S _ { i }$ 的直径 }.

在 $S _ { i }$ 上任取一点 $( \xi _ { i } , \eta _ { i } , \zeta _ { i } ) ( i = 1 , 2 , \cdots , n )$ ，若存在极限

$$
\lim _ {\| T \| \rightarrow 0} \sum_ {i = 1} ^ {n} f (\xi_ {i}, \eta_ {i}, \zeta_ {i}) \Delta S _ {i} = I
$$

且与分割 T 及 $( \xi _ { i } , \eta _ { i } , \zeta _ { i } )$ 的取法无关，则称此极限为 $f ( x , y , z )$ 在 S 上的第一型曲面积分记作

$$
I = \iint_ {S} f (x, y, z) \mathrm{d} S\tag{1}
$$

## 第一型曲面积分

于是，前述曲面块的质量由第一型曲面积分表示为：

$$
m = \iint_ {S} \rho (x, y, z) \mathrm{d} S.
$$

特别地，当 $f ( x , y , z ) \equiv 1$ 时，曲面积分 $\textstyle \int \int \mathrm { d } S$ 就是曲面块 S 的面积.第一型曲面积分的性质完全类似于第一类曲线积分, 请读者自行写出

## 第一型曲面积分的计算

## 第一型曲面积分需要化为二重积分来计算

定理 (22.1)

设有光滑曲面 $S : z = z ( x , y ) , ( x , y ) \in D \ , \ f ( x , y , z )$ 为 S 上的连续函数，则

$$
\iint_ {S} f (x, y, z) \mathrm{d} S = \iint_ {D} f (x, y, z (x, y)) \sqrt {1 + z _ {x} ^ {2} + z _ {y} ^ {2}} \mathrm{d} x \mathrm{d} y\tag{2}
$$

(定理证明与曲线积分的定理 20.1 相仿, 不再详述)

<table><tr><td>例(1)</td></tr><tr><td>计算</td></tr><tr><td> $\iint_{S} \frac{1}{z} dS$ </td></tr><tr><td>其中S是球面 $x^{2} + y^{2} + z^{2} = a^{2}$ 被平面 $z = h (0 < h < a)$ 所截得的顶部(图22-1).</td></tr></table>

![](images/760346fbbe1d0ddfb05dedaa924bbfe326f1aaefaeb3d8725f40e7ea3f7d755d.jpg)  
图22-1

解：曲面 S 的方程为 $z = { \sqrt { a ^ { 2 } - x ^ { 2 } - y ^ { 2 } } }$ ，定义域 D 为圆域 $x ^ { 2 } + y ^ { 2 } \leq a ^ { 2 } - h ^ { 2 }$ 由于

$$
\sqrt {1 + z _ {x} ^ {2} + z _ {y} ^ {2}} = \frac {a}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}}
$$

因此由公式 (2) 求得

$$
\begin{array}{l} \iint_ {S} \frac {\mathrm{d} S}{z} = \iint_ {D} \frac {a}{a ^ {2} - x ^ {2} - y ^ {2}} d x d y \\ \qquad = \int_ {0} ^ {2 \pi} \mathrm{d} \theta \int_ {0} ^ {\sqrt {a ^ {2} - h ^ {2}}} \frac {a}{a ^ {2} - r ^ {2}} r \mathrm{d} r \\ \qquad = 2 \pi a \int_ {0} ^ {\sqrt {a ^ {2} - h ^ {2}}} \frac {r}{a ^ {2} - r ^ {2}} \mathrm{d} r \\ \qquad = - \pi a \ln (a ^ {2} - r ^ {2}) \Big | _ {0} ^ {\sqrt {a ^ {2} - h ^ {2}}} \\ \qquad = 2 a \pi \ln \frac {a}{h}. \end{array}
$$

例 (2)计算 $\begin{array} { l } { \displaystyle { \int } \int ( x y + z x + y z ) \mathsf { d } S } \end{array}$ 其中 S 为圆锥面 $z = { \sqrt { x ^ { 2 } + y ^ { 2 } } }$ 被圆柱面 $x ^ { 2 } + y ^ { 2 } = 2 a x$ 所割下的部分 (图 22-2).

![](images/08a1639423da5bb5b4ff4ab338dd667b383abea82dd5c046c68c19ffb3d99c18.jpg)  
图22-2

解：对于圆锥面 $z = { \sqrt { x ^ { 2 } + y ^ { 2 } } }$ ，有 $\begin{array} { r } { z _ { x } = \frac { x } { \sqrt { x ^ { 2 } + y ^ { 2 } } } , z _ { y } = \frac { y } { \sqrt { x ^ { 2 } + y ^ { 2 } } } , \quad \sqrt { 1 + z _ { x } ^ { 2 } + z _ { y } ^ { 2 } } = \sqrt { 2 } } \end{array}$

而 S 在 $x y$ 平面上的投影为 $D _ { ( x y ) } : ( x - a ) ^ { 2 } + y ^ { 2 } \leq a ^ { 2 }$

因此

$$
\begin{array}{l} \mathsf {I} = \iint_ {S} (x y + z x + y z) \mathrm{d} S \\ = \sqrt {2} \iint_ {D (x y)} \left(x y + (x + y) \sqrt {x ^ {2} + y ^ {2}}\right) \mathrm{d} x \mathrm{d} y. \end{array}
$$

用二重积分的极坐标变换,

$$
\begin{array}{l} \mathsf {I} = \sqrt {2} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} (\sin t \cos t + \sin t + \cos t) \mathrm{d} t \int_ {0} ^ {2 a \cos t} r ^ {3} \mathrm{d} r \\ = 4 \sqrt {2} a ^ {4} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} (\sin t \cos t + \sin t + \cos t) \cos^ {4} t \mathrm{d} t \\ = 8 \sqrt {2} a ^ {4} \int_ {0} ^ {\frac {\pi}{2}} \cos^ {5} t d t = \frac {6 4}{1 5} \sqrt {2} a ^ {4}. \end{array}
$$

对于由参量形式表示的光滑曲面

$$
S: \left\{ \begin{array}{l} x = x (u, v), \\ y = y (u, v), \quad (u, v) \in D, \\ z = z (u, v), \end{array} \right.
$$

在 S 上第一型曲面积分的计算公式则为

$$
\begin{array}{l} \iint_ {S} f (x, y, z) \mathrm{d} S \\ = \iint_ {D} f (x (u, v), y (u, v), z (u, v)) \sqrt {E G - F ^ {2}} \mathrm{d} u \mathrm{d} v \end{array}\tag{3}
$$

其中

$$
\begin{array}{r l} & E = x _ {u} ^ {2} + y _ {u} ^ {2} + z _ {u} ^ {2}, \\ & F = x _ {u} x _ {v} + y _ {u} y _ {v} + z _ {u} z _ {v}, \\ & G = x _ {\nu} ^ {2} + y _ {\nu} ^ {2} + z _ {\nu} ^ {2}. \end{array}
$$

例 (3)

计算 $I = \int _ { S } z \mathrm { d } S$ ，其中 S 为螺旋面 (图 22-3) 的一部分:

$$
S: \left\{ \begin{array}{l} x = u \cos v, \\ y = u \sin v, (u, v) \in D, \\ z = v, \end{array} \right.
$$

$$
D: 0 \leq u \leq a, 0 \leq \nu \leq 2 \pi .
$$

![](images/4b28d467630a4ce07e9cd5d5d1a6b7e3b18dfaf4c12e5035ad9fa3840a72dc30.jpg)  
图22-3

解：先求出

$$
\begin{array}{l} E = x _ {u} ^ {2} + y _ {u} ^ {2} + z _ {u} ^ {2} = \cos^ {2} \nu + \sin^ {2} \nu = 1, \\ F = x _ {u} x _ {v} + y _ {u} y _ {v} + z _ {u} z _ {v} = - u \sin v \cos v + u \sin v \cos v = 0, \\ G = x _ {\nu} ^ {2} + y _ {\nu} ^ {2} + z _ {\nu} ^ {2} = u ^ {2} \sin^ {2} v + u ^ {2} \cos^ {2} v + 1 = 1 + u ^ {2}; \\ \sqrt {E G + F ^ {2}} = \sqrt {1 + u ^ {2}} \end{array}
$$

然后由公式 (3) 求得:

$$
\begin{array}{r l} & {\pmb {I} = \iint_ {D} \nu \sqrt {1 + u ^ {2}} \mathrm{d} u \mathrm{d} \nu = \int_ {0} ^ {2 \pi} \nu \mathrm{d} \nu \int_ {0} ^ {a} \sqrt {1 + u ^ {2}} \mathrm{d} u} \\ & {\qquad = 2 \pi^ {2} \left[ \frac {u}{2} \sqrt {1 + u ^ {2}} + \frac {1}{2} \ln (u + \sqrt {1 + u ^ {2}}) \right] _ {0} ^ {a}} \\ & {\qquad = \pi^ {2} [ a \sqrt {1 + a ^ {2}} + \ln (a + \sqrt {1 + a ^ {2}}) ].} \end{array}
$$

例 (4)

计算曲面积分 $J = \underset { S } { \iint } ( y ^ { 2 } + z ^ { 2 } ) \mathrm { d } S$ ，其中 S 是球面 $x ^ { 2 } + y ^ { 2 } + z ^ { 2 } = a ^ { 2 }$

解（解法一）记

$$
\begin{array}{c} {S _ {1}: z = \sqrt {a ^ {2} - x ^ {2} - y ^ {2}}, x ^ {2} + y ^ {2} \leq a ^ {2};} \\ {S _ {2}: z = - \sqrt {a ^ {2} - x ^ {2} - y ^ {2}}, x ^ {2} + y ^ {2} \leq a ^ {2}.} \end{array}
$$

根据计算公式 (2), 并使用极坐标变换, 可得

$$
\begin{array}{l} J = \iint_ {S _ {1}} (y ^ {2} + z ^ {2}) \mathrm{d} S + \iint_ {S _ {2}} (y ^ {2} + z ^ {2}) \mathrm{d} S \\ = 2 \iint_ {x ^ {2} + y ^ {2} \leq a ^ {2}} \frac {a (a ^ {2} - x ^ {2})}{\sqrt {a ^ {2} - x ^ {2} - y ^ {2}}} \mathrm{d} x \mathrm{d} y \end{array}
$$

$$
\begin{array}{r l} & {= 2 a \int_ {0} ^ {a} \mathrm{d} r \int_ {0} ^ {2 \pi} \frac {a ^ {2} - r ^ {2} \cos^ {2} \theta}{\sqrt {a ^ {2} - r ^ {2}}} r \mathrm{d} \theta} \\ & {= 2 \pi a \int_ {0} ^ {a} \frac {2 a ^ {2} - r ^ {2}}{\sqrt {a ^ {2} - r ^ {2}}} r \mathrm{d} r} \\ & {= \pi a \int_ {0} ^ {a ^ {2}} \left(\frac {a ^ {2}}{\sqrt {a ^ {2} - t}} + \sqrt {a ^ {2} - t}\right) \mathrm{d} t} \\ & {= \frac {8}{3} \pi a ^ {4}.} \end{array}
$$

例 (4, 续)

计算曲面积分 $J = \underset { S } { \iint } ( y ^ { 2 } + z ^ { 2 } ) \mathrm { d } S$ ，其中 S 是球面 $x ^ { 2 } + y ^ { 2 } + z ^ { 2 } = a ^ { 2 }$

（解法二）

S 的参数方程为

$$
x = a \sin \varphi \cos \theta , y = a \sin \varphi \sin \theta , z = \cos \varphi , (\varphi , \theta) \in [ 0, \pi ] \times [ 0, 2 \pi ]
$$

按 (3) 式计算如下:

$$
E = a ^ {2} \cos^ {2} \varphi \cos^ {2} \theta + a ^ {2} \cos^ {2} \varphi \sin^ {2} \theta + a ^ {2} \sin^ {2} \varphi = a ^ {2},
$$

$$
F = - a ^ {2} \sin \varphi \cos \varphi \sin \theta \cos \theta + a ^ {2} \sin \varphi \cos \varphi \sin \theta \cos \theta = 0,
$$

$$
G = a ^ {2} \sin^ {2} \varphi \sin^ {2} \theta + a ^ {2} \sin^ {2} \varphi \cos^ {2} \theta = a ^ {2} \sin^ {2} \varphi ,
$$

$$
\begin{array}{c} \sqrt {E G - F ^ {2}} = \sqrt {a ^ {4} \sin^ {2} \varphi} = a ^ {2} \sin \varphi \\ J = \iint_ {D} (a ^ {2} \sin^ {2} \varphi \sin^ {2} \theta + a ^ {2} \cos^ {2} \varphi) \cdot a ^ {2} \sin \varphi \mathrm{d} \varphi \mathrm{d} \theta \\ = a ^ {4} \int_ {0} ^ {2 \pi} \mathrm{d} \theta \int_ {0} ^ {\pi} (\sin^ {2} \theta + \cos^ {2} \theta \cos^ {2} \varphi) \sin \varphi \mathrm{d} \varphi \\ = 2 a ^ {4} \int_ {0} ^ {2 \pi} (\sin^ {2} \theta + \frac {1}{3} \cos^ {2} \theta) \mathrm{d} \theta = \frac {8}{3} \pi a ^ {4}. \end{array}
$$

(解法三)

$$
f (x, y, z) = x ^ {2}, g (x, y, z) = y ^ {2}, (x, y, z) \in S
$$

由于S 关于平面 $x = y$ 对称，且在对称点 $( x , y , z )$ 与 $( y , x , z ) \in S$ 处有 $f ( x , y , z ) = g ( x , y , z )$ 因此

$$
\iint_ {S} f (x, y, z) \mathrm{d} S = \iint_ {S} g (x, y, z) \mathrm{d} S
$$

即 $\textstyle \int _ { S } { \boldsymbol { x } } ^ { 2 } \mathrm { d } S = \int _ { S } { \boldsymbol { y } } ^ { 2 } \mathrm { d } S$ . 类似的，有 $\textstyle \int _ { S } { \boldsymbol { x } } ^ { 2 } \mathrm { d } S = \int _ { S } { \boldsymbol { z } } ^ { 2 } \mathrm { d } S$

由此得到

$$
\begin{array}{l} \iint_ {S} (y ^ {2} + z ^ {2}) \mathrm{d} S = \frac {2}{3} \iint_ {S} (x ^ {2} + y ^ {2} + z ^ {2}) \mathrm{d} S \\ = \frac {2}{3} a ^ {2} \iint_ {S} \mathrm{d} S ^ {2} = \frac {2}{3} a ^ {2} \Delta S ^ {2} = \frac {8}{3} \pi a ^ {4} \end{array}
$$

## 复习思考题

1. 设可求面积的曲面 S 的方程为 $z = z ( x , y ) , ( x , y ) \in D$ ，质量分布的密度函数为 $\rho ( x , y , z )$ C试导出曲面快 S 的重心和转动惯量公式

2. 试讨论第一型曲面积分的轮换对称性

3. 给出第一型曲面积分的中值定理, 并加以证明

4. 模仿定理 20.1 的证明, 写出定理 22.1 的证明.