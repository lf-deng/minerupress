# $\mathbb{R}^2$ 上的完备性定理

# 1. 平面点列的收敛性定义及柯西准则

反映实数系完备性的几个等价定理, 构成了一元函数极限理论的基础.

现在把这些定理推广到 $\mathbb{R}^2$ ，它们同样是二元函数极限理论的基础

# 定义 (1. 收敛)

设 $\{P_n\} \subset \mathbb{R}^2$ 为一列点, $P_0 \in \mathbb{R}^2$ 为一固定点.

若 $\forall \varepsilon > 0, \exists N \in \mathrm{N}_{+}$ , 使当 $n > N$ 时, $P_{n} \in U(P_{0}; \varepsilon)$ , 则称点列 $\{P_{n}\}$ 收敛于点 $P_{0}$ , 记作

$$
\lim _ {n \to \infty} P _ {n} = P _ {0} \text {或} P _ {n} \to P _ {0} (n \to \infty).
$$

当 $P_{n}$ 与 $P_{0}$ 分别为 $(x_{n}, y_{n})$ 与 $(x_{0}, y_{0})$ 时，显然有

$$
\lim _ {n \to \infty} P _ {n} = P _ {0} \Leftrightarrow \lim _ {n \to \infty} x _ {n} = x _ {0} \text {且} \lim _ {n \to \infty} y _ {n} = y _ {0};
$$

若记 $\rho_{n}=\rho(P_{n},P_{0})$ ，其中 $\rho$ 为两点间距离，同样地有

$$
\lim _ {n \to \infty} P _ {n} = P _ {0} \Leftrightarrow \lim _ {n \to \infty} \rho_ {n} = 0.
$$

由于点列极限的这两种等价形式都是数列极限，因此立即得到下述关于平面点列的收敛原理.

# 定理 (16.1 柯西准则)

$\{P_{n}\}\subset\mathbb{R}^{2}$ 收敛的充要条件是:

$\forall \varepsilon > 0, \exists N \in \mathbf{N}_{+}$ , 使当 $n > N$ 时, 都有

$$
\rho \left(P _ {n}, P _ {n + p}\right) <   \varepsilon , \quad \forall p \in \mathrm{N} _ {+}. \tag {6}
$$

# 证明.

必要性

设 $\lim_{n\to \infty}P_n = P_0$ ，则由定义 $1,\forall \varepsilon >0,\exists N\in \mathbf{N}_{+}$ ，当 $n > N$ （也有 $n + p > N$ ）时，恒有

$$
\rho \left(P _ {n}, P _ {0}\right) <   \frac {\varepsilon}{2}, \quad \rho \left(P _ {n + p}, P _ {0}\right) <   \frac {\varepsilon}{2}.
$$

应用三角形不等式，立刻得到

$$
\rho \left(P _ {n}, P _ {n + p}\right) \leq \rho \left(P _ {n}, P _ {0}\right) + \rho \left(P _ {n + p}, P _ {0}\right) <   \varepsilon .
$$

# 定理 (16.1 柯西准则（续）)

$\{P_{n}\}\subset\mathbb{R}^{2}$ 收敛的充要条件是:

$\forall \varepsilon > 0, \exists N \in \mathbb{N}_{+}$ , 使当 $n > N$ 时, 都有

$$
\rho \left(P _ {n}, P _ {n + p}\right) <   \varepsilon , \quad \forall p \in \mathrm{N} _ {+}. \tag {6}
$$

# 证明（续）.

充分性

当 (6) 式成立时, 同时有

$$
\left| x _ {n + p} - x _ {n} \right| \leq \rho \left(P _ {n}, P _ {n + p}\right) <   \varepsilon ,
$$

$$
\left| y _ {n + p} - y _ {n} \right| \leq \rho \left(P _ {n}, P _ {n + p}\right) <   \varepsilon .
$$

这说明 $\{x_{n}\}$ 和 $\{y_{n}\}$ 都满足关于数列的柯西准则，所以它们都收敛.

设 $\lim_{n\to \infty}x_n = x_0,\lim_{n\to \infty}y_n = y_0$ ，从而由点列收敛概念，推知 $\{P_n\}$ 收敛于点 $P_0(x_0,y_0)$

例 (6)

$P_{0}$ 为 E 的聚点 $\Leftrightarrow$ 存在各项互异的 $\{P_{n}\} \subset E$ ，使得 $\lim_{n \to \infty} P_{n} = P_{0}$ .

(这是一个重要命题, 证明留作习题.)

# 2. 区域套定理.

# 定理 (16.2 闭域套定理)

设 $\{D_n\}$ 是 $\mathbb{R}^2$ 中的一列闭域, 它满足:

(i) $D_{n}\supset D_{n + 1},n = 1,2,\dots ;$

(ii) $d_{n} = d(D_{n}),\lim_{n\to \infty}d_{n} = 0.$ 则存在惟一的点

$$
P _ {0} \in D _ {n}, n = 1, 2, \dots .
$$

证 如图 16-7 所示, 任取点列 $P_{n} \in D_{n}, n = 1, 2, \cdots$ .

1) 由于 $D_{n+p} \subset D_n$ ，因此 $P_n, P_{n+p} \in D_n$

从而有

$$
\rho \left(P _ {n}, P _ {n + p}\right) \leq d _ {n} \rightarrow 0, n \rightarrow \infty .
$$

由柯西准则，存在 $P_0\in \mathbf{R}^2$ ，使得

$$
\lim _ {n \to \infty} P _ {n} = P _ {0}.
$$

![](images/330ddf5f23d6c9696216b7cde77d78fa85c89d1e09d67c5b675a470bbc747761.jpg)

<details>
<summary>text_image</summary>

D_{n+p}
D_n
P_n + p
P_{n+p}
P_0
</details>

2) 任意取定 n, 对任何正整数 p, 有 $P_{n+p} \in D_{n+p} \subset D_n$ .

再令 $p \rightarrow \infty$ ，由于 $D_{n}$ 是闭域，故必定是闭集，因此 $D_{n}$ 的聚点必定属于 $D_{n}$ ，则得

$$
P _ {0} = \lim _ {p \rightarrow \infty} P _ {n + p} \in D _ {n}, n = 1, 2, \dots .
$$

3) 最后证明 $P_{0}$ 的惟一性. 若还有 $P_{0}^{\prime} \in D_{n}, n = 1, 2, \cdots$ , 则由

$$
\rho \left(P _ {0}, P _ {0} ^ {\prime}\right) \leq \rho \left(P _ {0}, P _ {n}\right) + \rho \left(P _ {0} ^ {\prime}, P _ {n}\right) \leq 2 d _ {n} \rightarrow 0, n \rightarrow \infty ,
$$

得到 $\rho(P_{0},P_{0}^{\prime})=0,$ 即 $P_{0}=P_{0}^{\prime}.$

# 推论

对上述闭域套 $\{D_{n}\}, \forall\varepsilon>0, \exists N\in N_{+}$ ，当 n>N 时， $D_{n}\subset U(P_{0};\varepsilon)$ .

注 把 $\{D_{n}\}$ 改为闭集套时, 上面的命题同样成立.

# 定理 (16.3 聚点定理)

若 $E \subset \mathbb{R}^2$ 为有界无限点集, 则 $E$ 在 $\mathbb{R}^2$ 中至少有一个聚点.

证 现用闭域套定理来证明. 由于 $E$ 有界, 故存在一个闭正方形 $D_{1} \supset E$ . 如图 16-8 所示, 把 $D_{1}$ 分成四个相同的小正方形, 则在其中至少有一小闭正方形含有 $E$ 中无限多个点, 把它记为 $D_{2}$ .

$D_{2}$ 如上法分成四个更小的正方形，其中又至少有一个小闭正方形 $D_{3}$ 含有 $E$ 的无限多个点．如此下去，得到一个闭正方形序列：

$$
D _ {1} \supset D _ {2} \supset D _ {3} \supset \dots .
$$

很显然， $\{D_n\}$ 的边长随着 $n\to \infty$ 而趋于零

![](images/2e471c991d62842f4458319572180747ee0201670b7c85637e0bdace97b4d0fe.jpg)

<details>
<summary>text_image</summary>

D₁
E
D₃
D₂
</details>

图16-8

于是由闭域套定理，存在一点

$$
M _ {0} \in D _ {n}, n = 1, 2, \dots .
$$

最后, 由区域套定理的推论, $\forall \varepsilon > 0$ , 当 $n$ 充分大时, $D_{n} \subset U(M_{0}; \varepsilon)$ . 又由 $D_{n}$ 的取法, 知道 $U(M_{0}; \varepsilon)$ 中含有 $E$ 的无限多个点, 这就证得了 $M_{0}$ 是 $E$ 的聚点.

# 推论

任一有界无限点列 $\{P_n\} \subset \mathbb{R}^2$ 必存在收敛子列 $\{P_{n_k}\}$ .

(证明可仿照 R 中的相应命题去进行.)

# 有限覆盖定理（一维）

# 证明步骤

# 1. 假设与目标

考虑闭区间 $[a, b]$ 和其一族开覆盖 $\{U_{\alpha}\}_{\alpha \in A}$ 。假设这族开覆盖没有有限子覆盖，即无法从中选出有限多个 $U_{\alpha_t}$ 覆盖整个 $[a, b]$ 。我们的目标是证明这种假设必然导致矛盾，从而证明必存在有限子覆盖。

# 2. 构造嵌套区间序列

利用区间二分法，将区间逐步分割：

- 令 $I_0 = [a, b]$ 。  
- 将 $I_0$ 平均分为左右两个闭区间： $I_1^1 = [a, \frac{a + b}{2}]$ 和 $I_1^2 = [\frac{a + b}{2}, b]$ 。  
- 由于假设 $[a, b]$ 不能被有限多个开集覆盖，至少存在一个半区间（记为 $I_1$ ）也不能被有限个开集覆盖。否则，如果两个半区间各自都有有限子覆盖，则两者并联起来就是 $[a, b]$ 的有限覆盖，与假设矛盾。  
- 对选定的 $I_{1}$ ，继续同样方法，将其均分成两个闭区间，并在其中选取一个也无法用有限个开集覆盖的子区间 $I_{2}$ 。  
- 如此构造得到一列嵌套的闭区间

$$
I _ {0} \supset I _ {1} \supset I _ {2} \supset \dots
$$

且每个 $I_{n}$ 均无法被有限个 $U_{\alpha}$ 覆盖。

# 3. 利用区间套定理

由区间套定理（或闭区间嵌套定理）可知，所有嵌套的闭区间 $I_{n}$ 的交集

$$
\bigcap_ {n = 0} ^ {\infty} I _ {n}
$$

非空。设取一个点 x 属于这个交集，则 $x \in [a, b]$ 。

# 4. 利用开覆盖的局部性质

因为 $\{U_{\alpha}\}$ 是 $[a,b]$ 的开覆盖，所以存在某个开集 $U_{\alpha_0}$ 使得 $x\in U_{\alpha_0}$

由于 $U_{\alpha_0}$ 为开集，存在一个正数 $\delta > 0$ 使得

$$
(x - \delta , x + \delta) \subset U _ {\alpha_ {0}}.
$$

另一方面，由于区间 $I_{n}$ 的直径趋于零，当 $n$ 足够大时， $I_{n}$ 的长度小于 $\delta$ ，且 $x \in I_{n}$ 意味着整个 $I_{n} \subset (x - \delta, x + \delta)$ 。

# 5. 矛盾的产生

于是，对于足够大的 $n$ ，区间 $I_{n}$ 完全包含于 $U_{\alpha_0}$ 中，从而 $I_{n}$ 可以由单个开集 $U_{\alpha_0}$ 覆盖，即 $I_{n}$ 有一个有限（仅一个元素）的子覆盖。

这与构造 $I_{n}$ 时的条件“每个 $I_{n}$ 不能被有限个 $U_{\alpha}$ 覆盖”矛盾。

# 定理 (16.4 有限覆盖定理)

设 $D \subset R^{2}$ 为一有界闭域, $\{\Delta_{a}\}$ 为一族开域, 它覆盖了 D (即 $D \subset \bigcup_{\alpha} \Delta_{\alpha}$ ). 则在 $\{\Delta_{\alpha}\}$ 中必存在有限个开域 $\Delta_{1}, \Delta_{2}, \cdots, \Delta_{n}$ , 它们同样覆盖了 D, 即

$$
D \subset \bigcup_ {i = 1} ^ {n} \Delta_ {i}.
$$

注 将本定理中的 $D$ 改设为有界闭集，而将 $\{\Delta_{\alpha}\}$ 改设为一族开集，此时定理结论依然成立.

# 例 (7\*)

设 $E \subset \mathbb{R}^2$ .

试证 E 为有界闭集 $\Longleftrightarrow$ E 的任一无穷子集 $E_{q}$ 必有聚点, 且聚点恒属于 E.

证（必要性）1) E 有界 $\Rightarrow E_{q}$ 有界，由聚点定理（若 $E \subset R^{2}$ 为有界无限点集，则 E 在 $R^{2}$ 中至少有一个聚点）， $E_{q}$ 必有聚点.

2) 又因 $E_{q}$ 的聚点亦为 $E$ 的聚点, 而 $E$ 是闭集, 所以该聚点必属于 $E$ .

# 例 (7\*(续))

设 $E\subset \mathbb{R}^2$

试证 E 为有界闭集 $\Longleftrightarrow$ E 的任一无穷子集 $E_{q}$ 必有聚点, 且聚点恒属于 E.

证（充分性）先证 E 为有界集. 倘若 E 为无界集, 存在各项互异的点列 $\{P_{k}\} \subset E$ , 使得

$$
\left| P _ {k} \right| = \rho (O, P _ {k}) > k, k = 1, 2, \dots .
$$

易见 $\{P_{k}\}$ 这个子集无聚点, 这与已知条件相矛盾.

再证 $E$ 为闭集．为此设 $P_0$ 为 $E$ 的任一聚点，由聚点的等价定义，存在各项互异的点列 $\{P_k\} \subset E$ ，使

$$
\lim _ {k \to \infty} P _ {k} = P _ {0}.
$$

现把 $\{P_k\}$ 看作 $E_{q}$ , 由条件 $E_{q}$ 的聚点 (即 $P_0$ ) 必属于 $E$ , 所以 $E$ 为闭集.

# 二元函数

1. 函数 (或映射) 是两个集合之间的一种确定的对应关系. $\mathbb{R}$ 到 $\mathbb{R}$ 的映射是一元函数, $\mathbb{R}^2$ 到 $\mathbb{R}$ 的映射则是二元函数.

# 定义 (2)

设平面点集 $D \subset \mathbb{R}^2$ ，若按照某对应法则 $f, D$ 中每一点 $P(x, y)$ 都有惟一确定的实数 $z$ 与之对应，则称 $f$ 为定义在 $D$ 上的二元函数（或称 $f$ 为 $D$ 到 $\mathbb{R}$ 的一个映射），记作

$$
f: D \rightarrow \mathbb {R} \tag {7}
$$

也可记作

$$
z = f (x, y), \quad (x, y) \in D;
$$

或点函数形式

$$
z = f (P), \quad P \in D.
$$

与一元函数相类似, 称 D 为 f 的定义域; 而称

$$
z = f (P) \text {或} z = f (x, y)
$$

为 $f$ 在点 $P$ 的函数值; 全体函数值的集合为 $f$ 的值域, 记作 $f(D) \subset \mathbb{R}$ . 通常把 $P$ 的坐标 $x$ 与 $y$ 称为 $f$ 的自变量, 而把 $z$ 称为因变量.

当把 $(x,y)\in D$ 和它所对应的 $z = f(x,y)$ 一起组成三维数组 $(x,y,z)$ 时，三维点集

$$
S = \{(x, y, z) \mid z = f (x, y), (x, y) \in D \} \subset \mathbb {R} ^ {3}
$$

就是二元函数 $f$ 的图象. 通常该图象是一空间曲面, $f$ 的定义域 $D$ 是该曲面在 $x\mathrm{Oy}$ 平面上的投影.

例 (8)

函数 $z = 2x + 5y$ 的图象是 $R^{3}$ 中的一个平面, 其定义域是 $R^{2}$ , 值域是 R.

# 例 (9)

$z = \sqrt{1 - (x^{2} + y^{2})}$ 的定义域是 $xOy$ 平面上的单位圆域 $\{(x, y) \mid x^{2} + y^{2} \leq 1\}$ ，值域为区间 [0, 1]，它的图象是以原点为中心的单位球面的上半部分（图 16-9）.

![](images/af1904d49280a05a4318d42e7a6a991211168cdf84f358725ec7361893710324.jpg)

<details>
<summary>text_image</summary>

图16-9
z
1
O
x
y
</details>

# 例 (10)

z = xy 是定义在 $R^{2}$ 上的函数，它的图象是过原点的双曲抛物面（图 16-10）

![](images/47795eff07121dc90d9ab969b36083d28a4ea7dbbe86903d5ac002942f4fb4a1.jpg)

<details>
<summary>text_image</summary>

z
O
y
x
图
</details>

图16-10

# 例 (11)

$z=\left[\sqrt{x^{2}+y^{2}}\right]$ 是定义在 $R^{2}$ 上的函数，值域是全体非负整数.

![](images/5918e4d57d5081ef7dc859681fd48b816ba636e9e4af423f8664673afa9f9c3c.jpg)

<details>
<summary>text_image</summary>

z
z = 2
z = 1
O
x
y
</details>

图16-11

2. 若二元函数的值域 $f(D)$ 是有界数集, 则称函数 $f$ 在 $D$ 上为一有界函数 (如例 9 中的函数).

否则, 若 $f(D)$ 是无界数集, 则称函数 $f$ 在 $D$ 上为一无界函数 (如例8、10、11中的函数). 与一元函数类似地, 设 $D \subset \mathbb{R}^2$ , 则有

$f$ 在 $D$ 上无界 $\Leftrightarrow \exists \{P_k\} \subset D$ , 使 $\lim_{k \to \infty} f(P_k) = \infty$ .

# 例 (12\*)

设函数（此函数在以后还有特殊用处）

$$
f (x, y) = \left\{ \begin{array}{l l} x y _ {x ^ {2} + y ^ {2}} ^ {x ^ {2} - y ^ {2}}, & (x, y) \neq (0, 0), \\ 0, & (x, y) = (0, 0). \end{array} \right.
$$

试用等高线法讨论曲面 $z = f(x, y)$ 的形状.

解 用 z = c (c 为一系列常数) 去截曲面 $z = f(x, y)$ ，得等高线方程

$$
x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} = c \text {或} x y \left(x ^ {2} - y ^ {2}\right) = c \left(x ^ {2} + y ^ {2}\right).
$$

当 c=0 时, 得 xOy 平面上的四条直线

$$
x = 0, y = 0, y = x, - x.
$$

当 $c \neq 0$ 时，由等高线的直角坐标方程难以看出它的形状。若把它化为极坐标方程，即令

$$
x = r \cos \theta , y = r \sin \theta ,
$$

得到

$$
r ^ {2} \sin 4 \theta = 4 c, \text {或} r ^ {2} = 4 c / \sin 4 \theta .
$$

如图 16 - 12 所示, 为 $c = 0, \pm1, \pm3, \pm5$ 所对应的一族等高线.

![](images/bf6d2425f23345e95b9a1f172010c78ae2959ba61eb0494eb6ea9808bec6ed13.jpg)

<details>
<summary>contour</summary>

| x    | y    | Value |
|------|------|-------|
| 0    | 0    | +5    |
| 0    | 1    | +3    |
| 0    | 2    | +1    |
| 0    | 3    | -5    |
| 0    | 4    | -3    |
| 0    | 5    | -1    |
| 1    | 0    | +5    |
| 1    | 1    | +3    |
| 1    | 2    | +1    |
| 1    | 3    | -5    |
| 1    | 4    | -3    |
| 1    | 5    | -1    |
| 2    | 0    | +5    |
| 2    | 1    | +3    |
| 2    | 2    | +1    |
| 2    | 3    | -5    |
| 2    | 4    | -3    |
| 2    | 5    | -1    |
| 3    | 0    | +5    |
| 3    | 1    | +3    |
| 3    | 2    | +1    |
| 3    | 3    | -5    |
| 3    | 4    | -3    |
| 3    | 5    | -1    |
| 4    | 0    | +5    |
| 4    | 1    | +3    |
| 4    | 2    | +1    |
| 4    | 3    | -5    |
| 4    | 4    | -3    |
| 4    | 5    | -1    |
| 5    | 0    | +5    |
| 5    | 1    | +3    |
| 5    | 2    | +1    |
| 5    | 3    | -5    |
| 5    | 4    | -3    |
| 5    | 5    | -1    |
| 6*   | 0    | +5    |
| 6*   | 1    | +3    |
| 6*   | 2    | +1    |
| 6*   | 3    | -5    |
| 6*   | 4    | -3    |
| 6*   | 5    | -1    |
| 7*   | 0    | +5    |
| 7*   | 1    | +3    |
| 7*   | 2    | +1    |
| 7*   | 3    | -5    |
| 7*   | 4    | -3    |
| 7*   | 5    | -1    |
| 8*   | 0    | +5    |
| 8*   | 1    | +3    |
| 8*   | 2    | +1    |
| 8*   | 3    | -5    |
| 8*   | 4    | -3    |
| 8*   | 5    | -1    |
| 9*   | 0    | +5    |
| 9*   | 1    | +3    |
| 9*   | 2    | +1    |
| 9*   | 3    | -5    |
| 9*   | 4    | -3    |
| 9*   | 5    | -1    |
| 10*  | 0    | +5    |
| 10*  | 1    | +3    |
| 10*  | 2    | +1    |
| 10*  | 3    | -5    |
| 10*  | 4    | -3    |
| 10*  | 5    | -1    |
| Note: The y-axis label is 'x' and the x-axis label is '4'. The y-axis label is 'y' and the x-axis label is 'x'. There are no labels for the data series. The values in the legend are explicitly labeled as '+5', '-5', or '-.5'.
</details>

图 10-12

由此便可想象曲面的大致形状如图 16-13 所示，坐标原点是曲面的一个鞍点，四道 “山谷” 与四道 “山脊” 在鞍点处相汇。

图16-13  
![](images/4ea953c7acd2cebd842a4c50488ab064316db1a31f3ff41b2ce6f18760dd2e16.jpg)

<details>
<summary>surface_3d</summary>

| x    | y      |
| ---- | ------ |
| -5   | 0      |
| -4   | 2      |
| -3   | 4      |
| -2   | 6      |
| -1   | 8      |
| 0    | 10     |
| 1    | 8      |
| 2    | 6      |
| 3    | 4      |
| 4    | 2      |
| 5    | 0      |
</details>

# n 元函数

所有 n 个有序实数组 $(x_{1}, x_{2}, \cdots, x_{n})$ 的全体称为 n 维向量空间，简称 n 维空间，记作 $R^{n}$ . 其中每个有序实数组 $(x_{1}, x_{2}, \cdots, x_{n})$ 称为 $R^{n}$ 中的一个点；n 个实数 $x_{1}, x_{2}, \cdots, x_{n}$ 是这个点的坐标.

设 E 为 $R^{n}$ 中的点集, 若有某个对应法则 f, 使 E 中每一点 $P(x_{1}, x_{2}, \cdots, x_{n})$ 都有惟一的一个实数 y 与之对应, 则称 f 为定义在 E 上的 n 元函数, 记作

$$
f: E \to \mathbb {R}
$$

也常写成

$$
y = f \left(x _ {1}, x _ {2}, \dots , x _ {n}\right), \left(x _ {1}, x _ {2}, \dots , x _ {n}\right) \in E,
$$

或 $y = f(P), P \in E.$

对于后一种被称为“点函数”的写法，它可使多元函数与一元函数在形式上尽量保持一致，以便仿照一元函数的办法来处理多元函数中的许多问题；

同时, 还可把二元函数的很多论断推广到 $n(\geq 3)$ 元函数中来.

# 复习思考题

1. 设 $E, F$ 分别是 $\mathbf{R}^2$ 中的开集和闭集. 试问在 $\mathbf{R}^3$ 中 $E$ 是否仍为开集? $F$ 是否仍为闭集?  
2. R 中的单调有界性定理和确界原理, 为什么在 $\mathbf{R}^2$ 中没有直接对应的命题?  
3. 为什么说 “在一切平面点集中, 只有 $R^{2}$ 与是既开又闭的点集”?

# 复习思考题

4. 前面正文中有如下命题: 设 $D \subset R^2$ , 则有

$$
f \text {在} D \text {上无界} \Leftrightarrow \exists \{P _ {k} \} \subset D, \text {使} \lim _ {k \to \infty} f (P _ {k}) = \infty .
$$

试为之写出证明.

5. 试讨论有哪些方法可用来论证如下命题：“若 $D \subset \mathbb{R}^2, A$ 是 $D$ 的内点， $B$ 是 $D$ 的外点，则直线段 $\overline{AB}$ 与 $\partial D$ 至少有一交点。”（参见图16-14.）

# 作业

P. 97

1. 单  
3.   
5.

# 数学分析

2025-2026 (2)

Ch. 16b

# 沈超敏

# 计算机科学与技术学院

# Ch. 16 多元函数的极限与连续

与一元函数的极限相类似，二元函数的极限同样是二元函数微积分的基础.

但因自变量个数的增多, 导致多元函数的极限有重极限与累次极限两种形式,

而 累次极限 是一元函数情形下所不会出现的.

# §2 二元函数的极限

一、二元函数的极限

二、累次极限

# 二元函数的极限

# 定义 (1)

设二元函数 $f$ 定义在 $D \subset \mathbb{R}^2$ 上, $P_0$ 为 $D$ 的一个聚点, $A$ 是一实数. 若 $\forall \varepsilon > 0, \exists \delta > 0$ , 使得当 $P \in U^\circ(P_0; \delta) \cap D$ 时, 都有

$$
| f (P) - A | <   \varepsilon ,
$$

则称 f 在 D 上当 $P \rightarrow P_{0}$ 时以 A 为极限, 记作

$$
\lim_{\substack{P\to P_{0}\\ P\in D}}f(P) = A.
$$

在对 $P \in D$ 不致产生误解时，也可简单地写作

$$
\lim _ {P \to P _ {0}} f (P) = A.
$$

当 $P, P_{0}$ 分别用坐标 $(x, y), (x_{0}, y_{0})$ 表示时，上式也常写作

$$
\lim _ {(x, y) \to (x _ {0}, y _ {0})} f (x, y) = A
$$

# 例 (1)

依定义验证 $\lim_{(x,y)\to (2,1)}(x^2 +xy + y^2) = 7.$

证 因为

$$
\begin{array}{l} \left| x ^ {2} + x y + y ^ {2} - 7 \right| = \left| (x ^ {2} - 4) + x y - 2 + (y ^ {2} - 1) \right| \\ = | (x + 2) (x - 2) + (x - 2) y + 2 (y - 1) + (y + 1) (y - 1) | \\ \leq | x - 2 | | x + y + 2 | + | y - 1 | | y + 3 |. \\ \end{array}
$$

不妨先限制在点 $(2,1)$ 的方邻域

$$
\{(x, y) | | x - 2 | <   1, | y - 1 | <   1 \}
$$

内来讨论，于是有

$$
\begin{array}{l} | y + 3 | = | y - 1 + 4 | \leq | y - 1 | + 4 <   5 \\ {| x + y + 2 |} = {| (x - 2) + (y - 1) + 5 |} \\ \leq | x - 2 | + | y - 1 | + 5 <   7. \\ \end{array}
$$

所以

$$
\begin{array}{l} \left| x ^ {2} + x y + y ^ {2} - 7 \right| <   7 | x - 2 | + 5 | y - 1 | \\ <   7 (| x - 2 | + | y - 1 |). \\ \end{array}
$$

$\forall \varepsilon > 0$ ，取 $\delta = \min \left(1, \frac{\varepsilon}{14}\right)$ ，当 $|x - 2| < \delta, |y - 1| < \delta$ 且 $(x, y) \neq (2, 1)$ 时，就有

$$
\left| x ^ {2} + x y + y ^ {2} - 7 \right| <   7 \times 2 \delta = 1 4 \delta \leq \varepsilon .
$$

这就证得

$$
\lim _ {(x, y) \to (2, 1)} \left(x ^ {2} + x y + y ^ {2}\right) = 7
$$

# 例 (2)

$$
f (x, y) = \left\{ \begin{array}{c l} x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}}, & (x, y) \neq (0, 0), \\ 0, & (x, y) = (0, 0), \end{array} \right.
$$

证明 $\lim_{(x,y)\to(0,0)}f(x,y)=0.$

证（证法一） $\forall \varepsilon > 0$ ，由

$$
\left| x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} - 0 \right| \leq \frac {x ^ {2} + y ^ {2}}{2} \left| \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} \right| = \frac {1}{2} \left| x ^ {2} - y ^ {2} \right| \leq \frac {1}{2} \left(x ^ {2} + y ^ {2}\right),
$$

可知 $\exists\delta=\sqrt{2\varepsilon}$ ，当 $0<\sqrt{x^{2}+y^{2}}<\delta$ 时，便有

$$
\left| x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} - 0 \right| <   \varepsilon
$$

故 $\lim_{(x,y)\to(0,0)}f(x,y)=0.$

注意 不要把上面的估计式错写成:

$$
\left| x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} - 0 \right| \leq \left| x y \frac {x ^ {2} - y ^ {2}}{2 x y} \right| \leq \frac {1}{2} \left(x ^ {2} + y ^ {2}\right),
$$

因为 $(x,y)\rightarrow(0,0)$ 的过程只要求 $(x,y)\neq(0,0)$ ，即 $x^{2}+y^{2}\neq0$ ，而并不要求 $xy\neq0$ .

(证法二) 作极坐标变换 $x = r \cos \varphi, y = r \sin \varphi$ . 这时 $(x, y) \to (0, 0)$ 等价于 $r \to 0$ (对任何 $\varphi$ ). 由于

$$
| f (x, y) - 0 | = \left| x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} \right|
$$

$$
= \frac {1}{4} r ^ {2} | \sin 4 \varphi | \leq \frac {1}{4} r ^ {2},
$$

因此, $\forall \varepsilon > 0$ , 只须 $r = \sqrt{x^2 + y^2} < \delta = 2\sqrt{\varepsilon}$ , 对任何 $\varphi$ 都有

$$
| f (x, y) - 0 | \leq {\frac {1}{4}} r ^ {2} <   \varepsilon ,   \text { 即 }   \lim _ {(x, y) \to (0, 0)} f (x, y) = 0.
$$

# 复习：海涅归结原则（上册 P. 51）

# 定理

f 在 $U^{\circ}(x_{0},\eta)$ 有定义. $\lim_{x\to x_{0}}f(x)$ 存在的充要条件是:

对于在 $U^{\circ}(x_0,\eta)$ 内以 $x_0$ 为极限的任何数列 $x_{n}$ , 极限 $\lim_{n\to \infty}f(x_n)$ 都存在, 并且相等.

归结原理的一个重要应用:

若存在 $\{x_{n}\},\{y_{n}\}\subset U^{\circ}(x_{0}),x_{n}\to x_{0},y_{n}\to x_{0}$ ，但是

$$
\lim _ {n \to \infty} f (x _ {n}) = A \neq B = \lim _ {n \to \infty} f (y _ {n}),
$$

则 $\lim_{x\to x_{0}}f(x)$ 不存在.

下述定理及其推论相当于一元函数极限的海涅归结原则（而且证明方法也相类似）.

# 定理 (16.5)

$\lim_{\substack{P\to P_{0}\\ P\in D}}f(P)=A$ 的充要条件是: 对于 D 的任一子集 E,

只要 $P_{0}$ 仍是 E 的聚点, 就有 $\lim_{\substack{P \to P_{0} \\ P \in E}} f(P) = A.$

# 推论 (1)

若 $\exists E_1 \subset D, P_0$ 是 $E_1$ 的聚点, 使 $\lim_{\substack{P \to P_0 \\ P \in E_1}} f(P)$ 不存在, 则 $\lim_{\substack{P \to P_0 \\ P \in D}} f(P)$ 也不存在.

# 推论 (2)

若 $\exists E_{1}, E_{2} \subset D, P_{0}$ 是它们的聚点, 使得

$$
\lim_{\substack{P\to P_{0}\\ P\in E_{1}}}f(P) = A_{1}\text{与} \lim_{\substack{P\to P_{0}\\ P\in E_{2}}}f(P) = A_{2}
$$

都存在, 但 $A_{1} \neq A_{2}$ , 则 $\lim_{\substack{P \to P_{0} \\ P \in D}} f(P)$ 不存在.

# 推论 (3)

极限 $\lim_{\substack{P\to P_0\\ P\in D}}f(P)$ 存在的充要条件是： $D$ 中任一满足条件 $P_{n}\neq P_{0}$ 且 $\lim_{n\to \infty}P_n = P_0$ 的点列 $\{P_n\}$ ，它所对应的函数列 $\{f(P_n)\}$ 都收敛.

# 例 (3)

讨论 $f(x,y)=\frac{xy}{x^{2}+y^{2}}$ 当 $(x,y)\rightarrow(0,0)$ 时是否存在极限。

解 当动点 $(x,y)$ 沿着直线 y=mx 而趋于定点 $(0,0)$ 时，由于 $f(x,y)=f(x,mx)=\frac{m}{1+m^{2}}$ ，因此有

$$
\lim_{\substack{(x,y)\to (0,0)\\ y = mx}}f(x,y) = \lim_{x\to 0}f(x,mx) = \frac{m}{1 + m^{2}}.
$$

这说明动点沿不同斜率 $m$ 的直线趋于原点时，对应的极限值不相同，因而所讨论的极限不存在.

# 例 (4)

$$
f (x, y) = \left\{ \begin{array}{l l} 1, & 0 <   y <   x ^ {2}, - \infty <   x <   + \infty \\ 0, & \text {其余部分}. \end{array} \right.
$$

![](images/a13d8884cb44722267c2f22f03867e22b2371b084280ed40aad602af9a6c5e1c.jpg)

<details>
<summary>text_image</summary>

f(x,y) = 0
f(x,y) = 1
f(x,y) = 1
f(x,y) = 0
y
x
O
</details>

图16-15

当 $(x,y)$ 沿任何直线趋于原点时，相应的 $f(x,y)$ 都趋于0，但这并不表明此函数在 $(x,y)\rightarrow (0,0)$ 时的极限为0．因为当 $(x,y)$ 沿抛物线 $y = kx^{2}(0 < k < 1)$ 趋于点 $O$ 时， $f(x,y)$ 将趋于1．所以极限 $\lim_{(x,y)\to (0,0)}f(x,y)$ 不存在.

例 (5\*)

$$
f (x, y) = {\frac {x y}{x + y}} \text { 在 } (x, y) \to (0, 0) \text { 时不存在极限 }.
$$

解 利用定理 16.5 的推论 2，找出两条路径，使得 $(x,y)\rightarrow(0,0)$ 时，得到两个相异的极限.

第一条路径简单地取 y = x，此时有

$$
\lim_{\substack{(x,y)\to (0,0)\\ (y = x)}}\frac{xy}{x + y} = \lim_{x\to 0}\frac{x^{2}}{2x} = 0.
$$

第二条路径可考虑能使 $f(x,y)=\frac{xy}{x+y}$ 的分子与分母化为同阶的无穷小, 导致极限不为 0.

按此思路的一种有效选择是取 $y = x^{2} - x$ . 此时得到

$$
\lim_{\substack{(x,y)\to (0,0)\\ (y = x^{2} - x)}}\frac{xy}{x + y} = \lim_{x\to 0}\frac{x\left(x^{2} - x\right)}{x^{2}} = \lim_{x\to 0}(x - 1) = -1,
$$

这就达到了预期的目的.

# 定义 (2)

设 $D$ 为二元函数 $f$ 的定义域, $P_0(x_0, y_0)$ 是 $D$ 的一个聚点. 若 $\forall M > 0, \exists \delta > 0$ , 使得 $\forall P(x, y) \in U^\circ(P_0; \delta) \cap D$ , 都有 $f(x, y) > M$ , 则称 $f$ 在 $D$ 上当 $P \to P_0$ 时, 有非正常 (improper) 极限 $+\infty$ , 记作

$$
\lim _ {(x, y) \to (x _ {0}, y _ {0})} f (x, y) = + \infty ,
$$

或

$$
\lim _ {P \to P _ {0}} f (P) = + \infty .
$$

仿此可类似地定义:

$$
\lim _ {P \to P _ {0}} f (P) = - \infty   \text {与}   \lim _ {P \to P _ {0}} f (P) = \infty .
$$

# 例 (6)

设 $f(x,y) = \frac{1}{2x^2 + 3y^2}$ . 证明

$$
\lim _ {(x, y) \to (0, 0)} f (x, y) = + \infty .
$$

# 证 此函数的图象见下图

![](images/9b557e975b71ac6ccb346ea61deae3a6740d5235122a8149cd09b04a13c19035.jpg)

<details>
<summary>natural_image</summary>

3D surface plot of a conical object with x, y, z axes labeled, showing grid lines without any text or symbols.
</details>

图16-16

因 $2x^{2} + 3y^{2} < 4(x^{2} + y^{2})$ ，故对 $\forall M > 0$ ，只需取 $\delta = \frac{1}{2\sqrt{M}}$

当 $0 < \sqrt{x^2 + y^2} < \frac{1}{2\sqrt{M}}$ 时，就有 $2x^{2} + 3y^{2} < \frac{1}{M}$ ，即 $\frac{1}{2x^2 + 3y^2} > M$ 。这就证得结果。

二元函数极限的四则法则与一元函数极限相仿, 特别把 $f(x, y)$ 看作点函数 $f(P)$ 时, 相应的证法也相同, 这里不再一一叙述.

# 累次极限

在上面讨论的 $\lim_{(x,y)\to (x_0,y_0)}f(x,y)$ 中，自变量 $(x,y)$ 是以任何方式趋于 $(x_0,y_0)$ 的，这种极限也称为重极限.

下面要考察 $x$ 与 $y$ 依一定的先后顺序，相继趋于 $x_0$ 与 $y_0$ 时 $f$ 的极限，这种极限称为累次极限.

# 定义 (3)

设 $f(x,y),(x,y)\in D,D$ 在 $x$ 轴、 $y$ 轴上的投影分别为 $X$ 、 $Y$ , 即

$$
X = \{x \mid (x, y) \in D \}, Y = \{y \mid (x, y) \in D \},
$$

$x_{0}, y_{0}$ 分别是 $X, Y$ 的聚点. 若对每一个 $y \in Y (y \neq y_{0})$ , 存在极限 $\lim_{x \to x_{0}} f(x, y)$ , 它一般与 $y$ 有关, 记作

$$
\varphi (y) = \lim _ {x \to x _ {0}} f (x, y)
$$

如果进一步还存在极限 $L = \lim_{y\to y_0}\varphi (y)$ ，则称此 $L$ 为 $f(x,y)$ 先对 $x(\rightarrow x_0)$ 后对 $y(\rightarrow y_0)$ 的累次极限，记作 $L = \lim_{y\to y_0}\lim_{x\to x_0}f(x,y)$

类似地可以定义先对 y 后对 x 的累次极限：

$$
K = \lim _ {x \to x _ {0}} \lim _ {y \to y _ {0}} f (x, y).
$$

注 累次极限与重极限是两个不同的概念，两者之间没有蕴含关系。下面三个例子将说明这一点。

# 例 (7)

设 $f(x, y) = \frac{xy}{x^2 + y^2}$ . 由例3知道 $f(x, y)$ 当 $(x, y) \to (0, 0)$ 时的重极限不存在. 但当 $y \neq 0$ 时, 有

$$
\lim _ {x \to 0} \frac {x y}{x ^ {2} + y ^ {2}} = 0,
$$

从而又有

$$
\lim _ {y \to 0} \lim _ {x \to 0} \frac {x y}{x ^ {2} + y ^ {2}} = 0.
$$

同理可得

$$
\lim _ {x \to 0} \lim _ {y \to 0} \frac {x y}{x ^ {2} + y ^ {2}} = 0.
$$

这说明 f 的两个累次极限都存在而且相等.

# 例 (8)

$$
f (x, y) = \frac {x ^ {2} + y ^ {2} + x - y}{x + y},
$$

它关于原点的两个累次极限分别为

$$
\begin{array}{l} \lim _ {y \to 0} \lim _ {x \to 0} \frac {x ^ {2} + y ^ {2} + x - y}{x + y} = \lim _ {y \to 0} \frac {y ^ {2} - y}{y} = \lim _ {y \to 0} (y - 1) = - 1, \\ \lim _ {x \to 0} \lim _ {y \to 0} \frac {x ^ {2} + y ^ {2} + x - y}{x + y} = \lim _ {x \to 0} \frac {x ^ {2} + x}{x} = \lim _ {x \to 0} (x + 1) = 1. \\ \end{array}
$$

当沿斜率不同的直线 $y = mx, (x, y) \to (0, 0)$ 时，有

$$
\lim_{\substack{(x,y)\to (0,0)\\ y = mx}}\frac{x^{2} + y^{2} + x - y}{x + y} = \frac{1 - m}{1 + m},
$$

因此该函数的重极限不存在.

例 (9)

$$
f (x, y) = x \sin {\frac {1}{y}} + y \sin {\frac {1}{x}}
$$

它关于原点的两个累次极限都不存在. 这是因为对任何 $y \neq 0$ , 而当 $x \to 0$ 时, $f$ 的第二项不存在极限.

同理, $f$ 的第一项当 $y \to 0$ 时也不存在极限.

但是由于

$$
\left| x \sin {\frac {1}{y}} + y \sin {\frac {1}{x}} \right| \leq | x | + | y |,
$$

故按定义知道 $(x,y)\rightarrow(0,0)$ 时 f 的重极限存在,且

$$
\lim _ {(x, y) \to (0, 0)} f (x, y) = 0.
$$

# 定理 (16.6)

若 $f(x,y)$ 的重极限 $\lim_{(x,y)\to (x_0,y_0)}f(x,y)$ 与累次极限 $\lim_{x\to x_0}\lim_{y\to y_0}f(x,y)$ 都存在，则两者必定相等.

证 设 $\lim_{(x,y)\to (x_0,y_0)}f(x,y) = A,$ 则 $\forall \varepsilon >0,\exists \delta >0,$ 使得当 $P(x,y)\in U^{\circ}(P_{0};\delta)$ 时，有

$$
\left| f (x, y) - A \right| <   \varepsilon . \tag {1}
$$

另由存在累次极限之假设，对任一满足不等式

$$
0 <   | x - x _ {0} | <   \delta \tag {2}
$$

的 $x$ ，存在极限

$$
\lim _ {y \to y _ {0}} f (x, y) = \varphi (x). \tag {3}
$$

回到不等式 (1), 让其中 $y \to y_0$ , 由 (3) 可得

$$
\left| \varphi (x) - A \right| \leq \varepsilon \tag {4}
$$

故由 (2), (4) 两式, 证得 $\lim_{x\to x_0}\varphi (x) = A$ ，即

$$
\lim _ {x \to x _ {0}} \lim _ {y \to y _ {0}} f (x, y) = \lim _ {(x, y) \to (x _ {0}, y _ {0})} f (x, y) = A.
$$

由这个定理立即导出如下两个便于应用的推论.

$$
| f (x, y) - A | <   \varepsilon .
$$

$$
0 <   | x - x _ {0} | <   \delta
$$

$$
\lim _ {y \to y _ {0}} f (x, y) = \varphi (x).
$$

# 推论 (1)

若重极限 $\lim_{(x,y)\to(x_{0},y_{0})}f(x,y)$ 和累次极限

$$
\lim _ {x \to x _ {0}} \lim _ {y \to y _ {0}} f (x, y), \lim _ {y \to y _ {0}} \lim _ {x \to x _ {0}} f (x, y)
$$

都存在，则三者必定相等.

# 推论 (2)

若累次极限

$$
\lim _ {x \to x _ {0}} \lim _ {y \to y _ {0}} f (x, y) \text {与} \lim _ {y \to y _ {0}} \lim _ {x \to x _ {0}} f (x, y)
$$

都存在但不相等, 则重极限 $\lim_{(x,y)\to(x_{0},y_{0})}f(x,y)$ 必定不存在.

# 注意:

(i) 定理 16.6 保证了在重极限与一个累次极限都存在时, 它们必相等. 但对另一个累次极限的存在性却得不出什么结论, 对此只需考察本节习题之 2(5).  
(ii) 推论 1 给出了累次极限次序可交换的一个充分条件.  
(iii) 推论 2 可被用来否定重极限的存在性 (如例 8).

# 例 (10\*)

设 $f(x,y)$ 在点 $P_{0}(x_{0},y_{0})$ 的某邻域 $U^{\circ}(P_{0})$ 内有定义, 且满足:

(i) 在 $U^{\circ}(P_{0})$ 内，对每个 $y \neq y_{0}$ ，存在极限

$$
\lim _ {x \to x _ {0}} f (x, y) = \psi (y);
$$

(ii) 在 $U^{\circ}(P_0)$ 内, 关于 $x$ 一致地存在极限

$$
\lim _ {y \to y _ {0}} f (x, y) = \varphi (x).
$$

试证明: $\lim_{x\to x_{0}}\lim_{y\to y_{0}}f(x,y)=\lim_{y\to y_{0}}\lim_{x\to x_{0}}f(x,y).$

证 $1^{\circ}$ （证明 $\lim_{y\to y_0}\psi (y) = A$ 存在）

$\forall\varepsilon>0,$ 由条件 (ii), 对一切 x 存在公共的 $\delta>0,$ 只要 $0<|y-y_{0}|<\delta$ (并使 $(x,y)\in U^{\circ}(P_{0})$ ), 便有

$$
| f (x, y) - \varphi (x) | <   \frac {\varepsilon}{2}.
$$

于是当 $0 < |y' - y_{0}| < \delta$ 时, 有

$$
\left| f (x, y) - f \left(x, y ^ {\prime}\right) \right| \leq \left| f (x, y) - \varphi (x) \right| + \left| f \left(x, y ^ {\prime}\right) - \varphi (x) \right| <   \varepsilon .
$$

再令 $x \to x_0$ ，由条件 (i) 又得

$$
\left| \psi (y) - \psi \left(y ^ {\prime}\right) \right| \leq \varepsilon .
$$

根据柯西准则, 证得 $\lim_{y\to y_0}\psi (y) = A$ 存在.

$2^{\circ}$ （证明 $\lim_{x\to x_0}\varphi (x) = A$ ）

$\forall \varepsilon > 0$ ，由

$$
| \varphi (x) - A | = | \varphi (x) - f (x, y) | + | f (x, y) - \psi (y) | + | \psi (y) - A |,
$$

利用条件 (ii) 与结论 $1^{\circ}$ , 当 $(x, y) \in U^{\circ}(P_{0})$ , 且 $y$ 与 $y_{0}$ 充分接近时, 可使

$$
| \varphi (x) - f (x, y) | <   \frac {\varepsilon}{3}, | \psi (y) - A | <   \frac {\varepsilon}{3};
$$

再将 y 固定, 由条件 (i), $\exists\delta > 0$ , 当 $0 < |x - x_{0}| < \delta$ 时, 又有

$$
| f (x, y) - \psi (y) | <   \frac {\varepsilon}{3}
$$

这就证得 $|\varphi (x) - A| < \varepsilon$ ，即

$$
\lim _ {x \to x _ {0}} \varphi (x) = \lim _ {y \to y _ {0}} \psi (y).
$$

注 本例给出了二累次极限相等的又一充分条件. 与定理 16.6 的推论 1 相比较, 在这里的条件 (i) 与 (ii) 成立时, 重极限 $\lim_{(x,y)\to(x_0,y_0)}f(x,y)$ 未必存在.

# 巩固题

3、设重极限 $\lim_{(x,y)\to (0,0)}f(x,y)$ 和累次极限 $\lim_{x\to 0}\lim_{y\to 0}f(x,y)$ 存在，则下列陈述正确的是（）

A. $\lim_{(x,y)\to(0,0)}f(x,y)=\lim_{x\to0}\lim_{y\to0}f(x,y)$   
B. $\lim_{y\to 0}\lim_{x\to 0}f(x,y)$ 一定存在  
C. $\lim_{y\to 0}\lim_{x\to 0}f(x,y)$ 一定不存在  
D. $\lim_{x\to0}\lim_{y\to0}f(x,y)=\lim_{y\to0}\lim_{x\to0}f(x,y)|$

$$
f (x, y) = x \sin \frac {1}{y} + y \sin \frac {1}{x} \quad (x \neq 0, y \neq 0)
$$

# 巩固题

3、设重极限 $\lim_{(x,y)\to (0,0)}f(x,y)$ 和累次极限 $\lim_{x\to 0}\lim_{y\to 0}f(x,y)$ 存在，则下列陈述正确的是（）

A. $\lim_{(x,y)\to(0,0)}f(x,y)=\lim_{x\to0}\lim_{y\to0}f(x,y)$   
B. $\lim_{y\to 0}\lim_{x\to 0}f(x,y)$ 一定存在  
C. $\lim_{y\to 0}\lim_{x\to 0}f(x,y)$ 一定不存在  
D. $\lim_{x\to 0}\lim_{y\to 0}f(x,y) = \lim_{y\to 0}\lim_{x\to 0}f(x,y)|$

$$
f (x, y) = x \sin {\frac {1}{y}} + y \sin {\frac {1}{x}} \quad (x \neq 0, y \neq 0)
$$

# 巩固题

$$
u (x, y) = x y \sin {\frac {1}{\sqrt {x ^ {2} + y ^ {2}}}} \quad (x, y) \neq 0
$$

在 $(0,0)$ 是否存在极限？

# 巩固题

# 步骤一：估计函数大小

我们知道 $|\sin (\cdot)|\leq 1$ ，所以有：

$$
| u (x, y) | = | x y | \cdot \left| \sin \left(\frac {1}{\sqrt {x ^ {2} + y ^ {2}}}\right) \right| \leq | x y |
$$

接下来对 $|xy|$ 进一步估计。

# 步骤二：转极坐标估计

设 $x = r\cos \theta ,y = r\sin \theta$ ，则：

$$
| x y | = | r \cos \theta \cdot r \sin \theta | = r ^ {2} | \cos \theta \sin \theta | \leq r ^ {2}
$$

所以我们有：

$$
| u (x, y) | \leq r ^ {2}
$$

# √ 步骤三：应用夹逼准则

因为当 $(x,y)\to (0,0)$ ，即 $r\to 0$ ，有：

$$
0 \leq | u (x, y) | \leq r ^ {2} \rightarrow 0
$$

# 复习思考题

试问累次极限 $\lim_{x\to x_0}\lim_{y\to y_0}f(x,y)$ 与 $\lim_{y\to y_0}\lim_{x\to x_0}f(x,y)$ 是否就是动点 $(x,y)$ 按图16-17中两条特殊路径 $l_{1}$ 与 $l_{2}$ 分别趋向 $(x_0,y_0)$ 时 $f(x,y)$ 的极限？并由此说明定理16.6的推论2与定理16.5的推论2是不是同一回事？

![](images/36d2286bee9052c122f2aa795ae4b6ab114aad4ed55b6fea65781b137ab6a382.jpg)

<details>
<summary>text_image</summary>

y
(x₀,y)
(x,y)
y
l₁
l₂
y₀
(x₀,y₀)
(x,y₀)
O
x₀
x
x
</details>

图16-17

# 作业

P 104

1 单、4

# 数学分析

2025-2026 (2)

Ch. 16c

# 沈超敏

# 计算机科学与技术学院

# 多元函数的极限与连续

无论是单元微积分还是多元微积分，其中所讨论的函数，最重要的一类就是连续函数.

二元函数连续性的定义比一元函数更一般化了些；而它们的局部性质与在有界闭域上的整体性质，二者完全相同.

# §3 二元函数的连续性

一、二元函数的连续性的概念  
二、有界闭域上连续函数的性质

# 二元函数的连续性的概念

# 1. 连续性

# 定义 (1)

设 $f$ 为定义在点集 $D \subset \mathbb{R}^2$ 上的二元函数, $P_0 \in D$ . 若 $\forall \varepsilon > 0, \exists \delta > 0$ , 只要 $P \in U(P_0; \delta) \cap D$ , 就有

$$
\left| f (P) - f \left(P _ {0}\right) \right| <   \varepsilon ,
$$

则称 f 关于集合 D 在点 $P_{0}$ 连续.

在不致误解的情形下, 也称 f 在点 $P_{0}$ 连续.

若 f 在 D 上任何点都关于集合 D 连续, 则称 f 为 D 上的连续函数.

由上述定义知道: 若 $P_{0}$ 是 D 的孤立点, 则 $P_{0}$ 必定是 f 的连续点.

若 $P_{0}$ 是 D 的聚点, 则 f 关于集合 D 在点 $P_{0}$ 连续等价于

$$
\lim_ {\substack {P \rightarrow P _ {0}\\P \in D}} f (P) = f \left(P _ {0}\right) \tag{2}
$$

如果 $P_0$ 是 $D$ 的聚点, 而 (2) 式不成立 (其含义与一元函数的对应情形相同), 则称 $P_0$ 是 $f$ 的不连续点 (或称间断点).

特别当 (2) 式极限存在, 但不等于 $f(P_0)$ 时, $P_0$ 是 $f$ 的可去间断点.

例如, $f(x,y) = x^{2} + xy + y^{2}$ (上节例1)

$$
f (x, y) = \left\{ \begin{array}{l l} x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}}, & (x, y) \neq (0, 0), \\ 0, & (x, y) = (0, 0), \end{array} \right. (\text {上节例} 2)
$$

在原点均连续

$$
f (x, y) = \frac {x y}{x ^ {2} + y ^ {2}} (\text {上节例} 3),
$$

$$
f (x, y) = \left\{ \begin{array}{l l} {1,} & {0 <   y <   x ^ {2}, - \infty <   x <   + \infty ,} \\ {0,} & {\text {其余部分}.} \end{array} \right. (\text {上节例} 4),
$$

在原点均不连续.

# 连续的例子

# 例 (2 上次课)

设

$$
f (x, y) = \left\{ \begin{array}{c l} x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}}, & (x, y) \neq (0, 0), \\ 0, & (x, y) = (0, 0), \end{array} \right.
$$

证明 $\lim_{(x,y)\to(0,0)}f(x,y)=0.$

证（证法一） $\forall \varepsilon > 0$ ，由

$$
\left| x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} - 0 \right| \leq \frac {x ^ {2} + y ^ {2}}{2} \left| \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} \right| = \frac {1}{2} \left| x ^ {2} - y ^ {2} \right| \leq \frac {1}{2} \left(x ^ {2} + y ^ {2}\right),
$$

可知 $\exists\delta=\sqrt{2\varepsilon}$ ，当 $0<\sqrt{x^{2}+y^{2}}<\delta$ 时，便有

$$
\left| x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}} - 0 \right| <   \varepsilon
$$

故 $\lim_{(x,y)\to(0,0)}f(x,y)=0.$

# 不连续的例子

# 例 (3 上次课)

讨论 $f(x,y)=\frac{xy}{x^{2}+y^{2}}$ 当 $(x,y)\rightarrow(0,0)$ 时是否存在极限。

解 当动点 $(x,y)$ 沿着直线 y=mx 而趋于定点 $(0,0)$ 时，由于 $f(x,y)=f(x,mx)=\frac{m}{1+m^{2}}$ ，因此有

$$
\lim_{\substack{(x,y)\to (0,0)\\ y = mx}}f(x,y) = \lim_{x\to 0}f(x,mx) = \frac{m}{1 + m^{2}}.
$$

这说明动点沿不同斜率 $m$ 的直线趋于原点时，对应的极限值不相同，因而所讨论的极限不存在.

# 稍作修改，使其在直线上连续

又若把上述例 3 的函数改为

$$
f (x, y) = \left\{ \begin{array}{l l} \frac {x y}{x ^ {2} + y ^ {2}}, & (x, y) \in \{(x, y) | y = m x, x \neq 0 \}, \\ \frac {m}{1 + m ^ {2}}, & (x, y) = (0, 0), \end{array} \right.
$$

其中 m 为固定实数, 亦即函数 f 只定义在 y = mx 上, 这时由于

$$
\lim_{\substack{(x,y)\to (0,0)\\ y = mx}}f(x,y) = \frac{m}{1 + m^{2}} = f(0,0),
$$

因此 f 在原点沿着直线 y = mx 是连续的.

# 例 (1)

讨论函数

$$
f (x, y) = \left\{ \begin{array}{l l} \frac {x ^ {\alpha}}{x ^ {2} + y ^ {2}}, & (x, y) \neq (0, 0), \\ 0, & (x, y) = (0, 0), \end{array} \right. (\alpha > 0)
$$

在坐标原点的连续性.

解 由于当 $\alpha > 2$ 且 $r \to 0$ 时,

$$
| f (r \cos \theta , r \sin \theta) | = \left| r ^ {\alpha - 2} (\cos \theta) ^ {\alpha} \right| \leq r ^ {\alpha - 2} \to 0,
$$

因此 $\lim_{(x,y)\to(0,0)}f(x,y)=0=f(0,0)$ ，此时 f 在原点连续；

而当 $\alpha \leq 2$ 时， $\lim_{(x,y) \to (0,0)} f(x,y)$ 不存在，此时 f 在原点间断。

# 2. 全增量与偏增量

设 $P_0(x_0,y_0), P(x,y) \in D, \Delta x = x - x_0, \Delta y = y - y_0$ ，称

$$
\begin{array}{l} \Delta z = \Delta f (x _ {0}, y _ {0}) = f (x, y) - f (x _ {0}, y _ {0}) \\ = f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right) \\ \end{array}
$$

为函数 f 在点 $P_{0}$ 的全增量.

和一元函数一样, 可用增量形式来描述连续性, 即当

$$
\lim_{\substack{(\Delta x,\Delta y)\to (0,0)\\ (x,y)\in D}}\Delta z = 0
$$

时，f 在点 $P_{0}$ 连续.

如果在全增量中取 $\Delta x = 0$ 或 $\Delta y = 0$ ，则相应得到的增量称为偏增量，分别记作

$$
\Delta_ {x} f \left(x _ {0}, y _ {0}\right) = f \left(x _ {0} + \Delta x, y _ {0}\right) - f \left(x _ {0}, y _ {0}\right),
$$

$$
\Delta_ {y} f \left(x _ {0}, y _ {0}\right) = f \left(x _ {0}, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right).
$$

一般说来，全增量并不等于相应的两个偏增量之和。

若一个偏增量的极限为零, 如 $\lim_{\Delta x \to 0} \Delta_x f(x_0, y_0) = 0$ , 则表示当固定 $y = y_0$ 时, $f(x, y_0)$ 作为 $x$ 的函数, 它在 $x_0$ 连续.

同理, 若 $\lim_{\Delta y\to0}\Delta_yf(x_0,y_0)=0$ , 则表示当固定 $x=x_0$ 时, $f(x_0,y)$ 在 $y_0$ 连续.

容易证明: 当 f 在其定义域的内点 $(x_{0}, y_{0})$ 连续时, $f(x, y_{0})$ 在 $x_{0}$ 、 $f(x_{0}, y)$ 在 $y_{0}$ 都连续.
但是反过来，由二元函数对单个自变量都连续，一般不能保证该函数的连续性（除非另外增加条件）.

例如二元函数

$$
f (x, y) = \left\{ \begin{array}{l l} 1, & x y \neq 0, \\ 0, & x y = 0 \end{array} \right.
$$

在原点处显然不连续, 但由于 $f(0, y) = f(x, 0) = 0$ , 因此它在原点处对 $x$ 和对 $y$ 分别都连续.

# 3. 连续函数的局部性质

若二元函数在某一点连续, 则与一元函数一样, 可以证明它在这一点近旁具有局部有界性、局部保号性以及相应的有理运算的各个法则.

下面只证明二元复合函数的连续性定理, 其余留给读者自己去练习.

# 定理 (16.7 复合函数连续性)

设函数 $u = \varphi(x, y)$ 和 $v = \psi(x, y)$ 在点 $P_0(x_0, y_0)$ 的某邻域内有定义，并在点 $P_0$ 连续； $f(u, v)$ 在点 $Q_0(u_0, v_0)$ 的某邻域内有定义，并在点 $Q_0$ 连续，其中

$$
u _ {0} = \varphi (x _ {0}, y _ {0}), v _ {0} = \psi (x _ {0}, y _ {0}).
$$

则复合函数 $g(x,y)=f(\varphi(x,y),\psi(x,y))$ 在点 $P_{0}$ 也 (关于 $(x,y)$ ) 连续.

证思路： $\forall \varepsilon ,g(x,y)$ 要找 $\delta$ ，而记 $u = u(x,y),v = v(x,y)$ 的 $\delta$ 为 $\delta_{1}$ ， $f(u,v)$ 的 $\delta$ 为 $\delta_{2}$ 取 $u = u(x,y),v = v(x,y)$ 的 $\varepsilon$ 为 $\delta_{2}$

由 f 在点 $Q_{0}$ (关于 $(u,v)$ ) 连续可知: $\forall \varepsilon > 0, \exists \delta_{2} > 0$ , 使得当

$|u-u_{0}|<\delta_{2},|v-v_{0}|<\delta_{2}$ 时，有

$$
\left| f (u, v) - f \left(u _ {0}, v _ {0}\right) \right| <   \varepsilon
$$

又由 $\varphi, \psi$ 在点 $P_0$ (关于 $(x, y)$ ) 连续可知: 对上述 $\delta_2 > 0$ , $\exists \delta > 0$ , 使得当 $|x - x_0| < \delta$ , $|y - y_0| < \delta$ 时, 有

$$
| u - u _ {0} | = | \varphi (u, v) - \varphi (u _ {0}, v _ {0}) | <   \delta_ {2},
$$

$$
| v - v _ {0} | = | \psi (u, v) - \psi (u _ {0}, v _ {0}) | <   \delta_ {2}.
$$

综合起来, 当 $\left|x-x_{0}\right|<\delta,\left|y-y_{0}\right|<\delta$ 时, 便有

$$
\left| g (x, y) - g \left(x _ {0}, y _ {0}\right) \right| = \left| f (u, v) - f \left(u _ {0}, v _ {0}\right) \right| <   \varepsilon .
$$

所以 $f(\varphi(x,y),\psi(x,y))$ 在点 $P_{0}(x_{0},y_{0})$ 连续.

![](images/e7c17728251a21639bbfb74f4425507feb5330a7fee320678b2667e76d94c769.jpg)

# 有界闭域上连续函数的性质

这可以看作闭区间上一元连续函数性质的推广.

# 定理 (16.8 最大、最小值定理)

若二元函数 $f$ 在有界闭域 $D \subset \mathbb{R}^2$ 上连续，则 $f$ 在 $D$ 上有界，且能取得最大值与最小值.

# 证 先证明 f 在 D 上有界.

倘若不然, 则 $\forall n \in N_{+}$ , 存在 $P_{n} \in D$ , 使得

$$
\boxed {| f (P _ {n}) | > n}, \quad n = 1, 2, \dots . \tag {3}
$$

于是得到一个有界点列 $\{P_{n}\}\subset D$ ，且能使 $\{P_{n}\}$ 中有无穷多个不同的点.

由聚点定理的推论（任一有界无限点列 $\{P_n\} \subset \mathbb{R}^2$ 必存在收敛子列 $\{P_{n_k}\}$ ， $\{P_n\}$ 存在收敛子列 $\{P_{n_k}\}$ ，设 $\lim_{k \to \infty} P_{n_k} = P_0$ 。因 $D$ 是闭域，从而 $P_0 \in D$ 。又因 $f$ 在 $D$ 上连续，当然在点 $P_0$ 也连续，于是有

$$
\boxed {\lim _ {k \to \infty} f \left(P _ {n _ {k}}\right) = f \left(P _ {0}\right).}
$$

这与不等式 (3) 矛盾, 所以 $f$ 是 $D$ 上的有界函数.

下面证明 f 在 D 上能取到最大、小值.

为此设

$$
m = \inf f (D), \quad M = \sup f (D).
$$

可证必有一点 $Q \in D$ ，使 $f(Q) = M$ （同理可证最小值）

如若不然, 对任意 $P \in D$ , 都有 $M - f(P) > 0$ . 考察 D 上的正值连续函数

$$
F (P) = \frac {1}{M - f (P)},
$$

由前面的证明知道, F 在 D 上有界.

又因 f 不能在 D 上达到上确界 M，所以存在收敛点列 $\{P_{n}\} \subset D$ ，使 $\lim_{n \to \infty} f(P_{n}) = M$ 。于是有 $\lim_{n \to \infty} F(P_{n}) = +\infty$ ，

这导致与 F 在 D 上有界的结论相矛盾, 从而证得 f 在 D 上能取到最大值.

![](images/f7842611d5b19534b5c50cd4472ca83fae29ad831035ba813f0c6c1e0a6f51c5.jpg)

# 定理 (16.9 一致连续性定理)

若函数 f 在有界闭域 $D \subset R^{2}$ 上连续，则 f 在 D 上一致连续.

即 $\forall \varepsilon > 0$ ，存在只依赖于 $\varepsilon$ 的 $\delta > 0$ ，使得对一切满足 $\rho(P, Q) < \delta$ 的点 $P, Q \in D$ ，必有

$$
| f (P) - f (Q) | <   \varepsilon .
$$

证 本定理可参照第七章的方法, 运用有限覆盖定理来证明. 这里我们用聚点定理证明.

倘若 f 在 D 上连续而不一致连续, 则存在某 $\varepsilon_{0} > 0$ , 对于任意小的 $\delta > 0$ , 例如 $\delta = 1/n, n = 1, 2, \cdots$ , 总有相应的 $P_{n}, Q_{n} \in D$ , 虽然 $\rho(P_{n}, Q_{n}) < 1/n$ , 但是 $|f(P_{n}) - f(Q_{n})| \geq \varepsilon_{0}$ .

由于 $D$ 为有界闭域, 因此存在收敛子列 $\{P_{n_k}\} \subset \{P_n\}$ , 并设 $\lim_{k\to \infty}P_{n_k} = P_0\in D$ . 再在 $\{Q_n\}$ 中取出与 $\{P_{n_k}\}$ 下标相同的子列 $\{Q_{n_k}\}$ , 则因

$$
0 \leq \rho \left(P _ {n _ {k}}, Q _ {n _ {k}}\right) <   1 / n _ {k} \rightarrow 0, k \rightarrow \infty ,
$$

有 $\lim_{k\to\infty}Q_{n_{k}}=\lim_{k\to\infty}P_{n_{k}}=P_{0}$ . 最后, 由 f 在 $P_{0}$ 连续, 得

$$
\lim _ {k \rightarrow \infty} | f (P _ {n _ {k}}) - f (Q _ {n _ {k}}) | = | f (P _ {0}) - f (P _ {0}) | = 0.
$$

这与 $\left|f\left(P_{n_{k}}\right)-f\left(Q_{n_{k}}\right)\right|\geq\varepsilon_{0}>0$ 相矛盾, 所以 f 在 D 上一致连续.

# 定理 (16.10 介值性定理)

设函数 $f$ 在区域 $D \subset \mathbb{R}^2$ 上连续, 若 $P_1, P_2$ 为 $D$ 中任意两点, 且 $f(P_1) < f(P_2)$ , 则对任何满足不等式

$$
f \left(P _ {1}\right) <   \mu <   f \left(P _ {2}\right) \tag {4}
$$

的实数 $\mu$ ，必存在点 $P_{0} \in D$ ，使得 $f(P_{0}) = \mu$ .

证 作辅助函数

$$
F (P) = f (P) - \mu , \quad P \in D.
$$

易见 $F$ 仍在 $D$ 上连续, 且由 (4) 式知道 $F(P_1) < 0$ , $F(P_2) > 0$ . 下面证明必存在 $P_0 \in D$ , 使 $F(P_0) = 0$ .

由于 $D$ 为区域, 我们可以用有限条都在 $D$ 中的折线连结 $P_{1}$ 和 $P_{2}$ (如图16-18). 若有某一个连接点所对应的函数值为0, 则定理得证.

否则从一端开始逐段检查, 必定存在某直线段, 使得 F 在它两端的函数值异号.

![](images/dfcf7145fb37e07f373b44771c7fe8f9e1f789e8557c8989c1622ebdc7f870cc.jpg)

<details>
<summary>text_image</summary>

y
D
P₁
P₂
O
x
</details>

图16-18

不失一般性, 设连结 $P_{1}(x_{1},y_{1})$ , $P_{2}(x_{2},y_{2})$ 的直线段含于 D, 其方程为

$$
\left\{ \begin{array}{l l} x = x _ {1} + t \left(x _ {2} - x _ {1}\right), & 0 \leq t \leq 1. \\ y = y _ {1} + t \left(y _ {2} - y _ {1}\right), \end{array} \right.
$$

在此直线段上, F 变为关于 t 的复合函数:

$$
G (t) = F \left(x _ {1} + t \left(x _ {2} - x _ {1}\right), y _ {1} + t \left(y _ {2} - y _ {1}\right)\right), 0 \leq t \leq 1.
$$

由于 $G$ 为 $[0,1]$ 上的一元连续函数，且

$$
F (P _ {1}) = G (0) <   0 <   G (1) = F (P _ {2}),
$$

因此由一元函数根的存在定理, 在 $(0,1)$ 内存在一点 $t_{0}$ , 使得 $G(t_{0})=0$ . 记

$$
x _ {0} = x _ {1} + t _ {0} \left(x _ {2} - x _ {1}\right), y _ {0} = y _ {1} + t _ {0} \left(y _ {2} - y _ {1}\right),
$$

则有 $P_{0}(x_{0},y_{0})\in D$ ，使得

$$
F \left(P _ {0}\right) = G \left(t _ {0}\right) = 0, \text {即} f \left(P _ {0}\right) = \mu .
$$

注1 由定理16.10又可知道，若 $f$ 为区域 $D$ 上的连续函数，则 $f(D)$ 必定是一个区间（有限或无限）.

注2 复合函数连续性定理与一致连续性定理中的有界闭域 $D$ 可以改为有界闭集（证明过程无原则性变化）.

但是介值性定理中所考察的点集 $D$ 只能假设是一区域，这是为了保证它具有连通性，而一般的开集或闭集是不一定具有连通性的.

# 例

$z = x^{2} + y^{2} - x - y$ 在 $x$ 轴、 $y$ 轴、 $x + y \leq 4$ 所围闭域的最大、最小值

例 (3)

设 $f(x,y)$ 在 $[a,b]\times [c,d]$ 上连续，又有函数序列 $\{\varphi_k(x)\}$ 在 $[a,b]$ 上一致收敛，且

$$
c \leq \varphi_ {k} (x) \leq d, x \in [ a, b ], k = 1, 2, \dots .
$$

试证 $\{F_{k}(x)\}=\{f(x,\varphi_{k}(x))\}$ 在 $[a,b]$ 上也一致收敛.

证 思路：要找 $K$ ，s.t. $|F_m(x) - F_n(x)| < \varepsilon$ ，该 $K$ 由 $\phi_k(x)$ 提供。由于 $F_k(x)$ 本质上是 $f(x)$ ，由 $f(x)$ 连续， $\exists \delta$ ，使 $|F_m(x) - F_n(x)| < \varepsilon$

由一致连续性定理知，f 在 $[a, b] \times [c, d]$ 上一致连续.

于是, $\forall \varepsilon > 0$ , $\exists \delta > 0$ , 当 $x \in [a, b]$ , $y', y'' \in [c, d]$ , 且 $|y' - y''| < \delta$ 时, 总有

$$
\left| f \left(x, y ^ {\prime}\right) - f \left(x, y ^ {\prime \prime}\right) \right| <   \varepsilon .
$$

又 $\{\varphi_k\}$ 在 $[a,b]$ 上一致收敛，故 $\exists K > 0$ ，当 $n,m > K$ 时，对一切 $x\in [a,b]$ ，有 $|\varphi_n(x) - \varphi_m(x)| <   \delta ;$

故又有 $|F_{n}(x) - F_{m}(x)| = |f(x,\varphi_{n}(x)) - f(x,\varphi_{m}(x))| < \varepsilon$ 。这就证得 $\{F_k(x)\}$ 在 $[a,b]$ 上一致收敛.

# 作业

p. 109

1 单、2

# 数学分析

2025-2026 (2)

Ch. 17a

# 沈超敏

# 计算机科学与技术学院

# 第十七章 多元函数微分学

# §1. 可微性与偏导数

① 可微性与全微分  
② 偏导数  
③ 可微性条件  
4 可微性的几何意义及应用

# 定义 (1)

设函数 $z = f(x,y)$ 在某邻域 $U(P_0)$ 内有定义. 对于 $P(x,y) = (x_0 + \Delta x,y_0 + \Delta y)\in U(P_0)$ , 若 $f$ 在 $P_0$ 的全增量 $\Delta z$ 可表示为:

$$
\Delta z = f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right) = A \Delta x + B \Delta y + o (\rho), \tag {1}
$$

其中 $A, B$ 是仅与点 $P_0$ 有关的常数， $\rho = \sqrt{\Delta x^2 + \Delta y^2}$ ，则称 $f$ 在 $P_0$ 可微。并称 (1) 式中关于 $\Delta x, \Delta y$ 的线性表达式 $A \Delta x + B \Delta y$ 为 $f$ 在 $P_0$ 的全微分，记作

$$
\mathrm{d} z | _ {P _ {0}} = \mathrm{d} f (x _ {0}, y _ {0}) = A \Delta x + B \Delta y. \tag {2}
$$

由 (1), (2), 当 $|\Delta x|, |\Delta y|$ 充分小时, 全微分 $\mathrm{d}z$ 可作为全增量 $\Delta z$ 的近似值, 于是:

$$
f (x, y) \approx f \left(x _ {0}, y _ {0}\right) + A \left(x - x _ {0}\right) + B \left(y - y _ {0}\right). \tag {3}
$$

在使用上, 有时也把 (1) 式写成:

$$
\Delta z = A \Delta x + B \Delta y + \alpha \Delta x + \beta \Delta y, \tag {4}
$$

这里 $\lim_{(\Delta x, \Delta y) \to (0, 0)} \alpha = \lim_{(\Delta x, \Delta y) \to (0, 0)} \beta = 0$ .

# 定义 (1)

设函数 $z = f(x,y)$ 在某邻域 $U(P_0)$ 内有定义. 对于 $P(x,y) = (x_0 + \Delta x,y_0 + \Delta y)\in U(P_0)$ , 若 $f$ 在 $P_0$ 的全增量 $\Delta z$ 可表示为:

$$
\Delta z = f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right) = A \Delta x + B \Delta y + o (\rho), \tag {1}
$$

其中 $A, B$ 是仅与点 $P_0$ 有关的常数， $\rho = \sqrt{\Delta x^2 + \Delta y^2}$ ，则称 $f$ 在 $P_0$ 可微。并称 (1) 式中关于 $\Delta x, \Delta y$ 的线性表达式 $A \Delta x + B \Delta y$ 为 $f$ 在 $P_0$ 的全微分，记作

$$
\mathrm{d} z | _ {P _ {0}} = \mathrm{d} f (x _ {0}, y _ {0}) = A \Delta x + B \Delta y. \tag {2}
$$

由 (1), (2), 当 $|\Delta x|, |\Delta y|$ 充分小时, 全微分 $\mathrm{d}z$ 可作为全增量 $\Delta z$ 的近似值, 于是:

$$
f (x, y) \approx f \left(x _ {0}, y _ {0}\right) + A \left(x - x _ {0}\right) + B \left(y - y _ {0}\right). \tag {3}
$$

在使用上, 有时也把 (1) 式写成:

$$
\Delta z = A \Delta x + B \Delta y + \alpha \Delta x + \beta \Delta y, \tag {4}
$$

这里 $\lim_{(\Delta x, \Delta y) \to (0, 0)} \alpha = \lim_{(\Delta x, \Delta y) \to (0, 0)} \beta = 0$ .

# 为什么 $o(\rho)$ 可以写成 $\alpha\Delta x + \beta\Delta y$ ，且 $\alpha, \beta \to 0?$

根据小 o 定义:

$$
\frac {o (\rho)}{\rho} \rightarrow 0
$$

也就是说：

$$
o (\rho) = \varepsilon (\Delta x, \Delta y) \cdot \rho , \quad \varepsilon \rightarrow 0
$$

于是可以构造：

$$
o (\rho) = \varepsilon \cdot \rho = \varepsilon \cdot \frac {\Delta x ^ {2} + \Delta y ^ {2}}{\rho}
$$

拆开：

$$
= \varepsilon \cdot \frac {\Delta x}{\rho} \Delta x + \varepsilon \cdot \frac {\Delta y}{\rho} \Delta y
$$

令

$$
\alpha = \varepsilon \cdot \frac {\Delta x}{\rho}, \quad \beta = \varepsilon \cdot \frac {\Delta y}{\rho}.
$$

于是

$$
o (\rho) = \alpha \Delta x + \beta \Delta y.
$$

因为

• $\varepsilon \rightarrow 0$ ,   
• $\frac{\Delta x}{\rho}$ , $\frac{\Delta y}{\rho}$ 有界（且 $\left|\frac{\Delta x}{\rho}\right|$ , $\left|\frac{\Delta y}{\rho}\right| \leq 1$ ）。

所以

$$
\alpha \to 0, \quad \beta \to 0.
$$

# 例 (1)

考察 $f(x,y)=xy$ 在任一点 $(x_{0},y_{0})$ 的可微性.

解 f 在点 $(x_{0}, y_{0})$ 处的全增量为

$$
\begin{array}{l} \Delta f \left(x _ {0}, y _ {0}\right) = \left(x _ {0} + \Delta x\right) \left(y _ {0} + \Delta y\right) - x _ {0} y _ {0} \\ = y _ {0} \Delta x + x _ {0} \Delta y + \Delta x \Delta y. \\ \end{array}
$$

由于 $\frac{|\Delta x\Delta y|}{\rho} = \rho \frac{|\Delta x|}{\rho} \frac{|\Delta y|}{\rho} \leq \rho \rightarrow 0$ when $\rho \rightarrow 0$ ,

因此 $\Delta x\Delta y = o(\rho)$ . 从而 f 在 $(x_{0}, y_{0})$ 可微, 且

$$
\mathrm{d} f = y _ {0} \Delta x + x _ {0} \Delta y
$$

# 偏导数

由一元函数微分学：若 $f(x)$ 在 $x_0$ 可微，则 $f(x_0 + \Delta x) - f(x_0) = A\Delta x + o(\Delta x)$ ，其中 $A = f'(x_0)$ .

当二元函数 $f(x,y)$ 在点 $(x_{0},y_{0})$ 可微时, (1) 式中的常数 A, B 应取怎样的值?

为此在

$$
\Delta z = A \Delta x + B \Delta y + \alpha \Delta x + \beta \Delta y, \tag {4}
$$

中先令 $\Delta y = 0 (\Delta x \neq 0)$ ，这时得到 f 关于 x 的偏增量为 $\Delta_{x}z = A\Delta x + \alpha\Delta x$ 或 $\frac{\Delta_{x}z}{\Delta x} = A + \alpha$ 。于是

$$
A = \lim _ {\Delta x \rightarrow 0} \frac {\Delta_ {x} z}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {f (x _ {0} + \Delta x , y _ {0}) - f (x _ {0} , y _ {0})}{\Delta x}. \tag {5}
$$

容易看出, (5) 式右边的极限正是关于 $x$ 的一元函数 $f(x, y_0)$ 在 $x = x_0$ 处的导数.

类似地, 在 (4) 式中令 $\Delta x = 0 (\Delta y \neq 0)$ , 又可得到

$$
B = \lim _ {\Delta y \rightarrow 0} \frac {\Delta_ {y} z}{\Delta y} = \lim _ {\Delta y \rightarrow 0} \frac {f (x _ {0} , y _ {0} + \Delta y) - f (x _ {0} , y _ {0})}{\Delta y}, \tag {6}
$$

它是关于 y 的一元函数 $f(x_{0}, y)$ 在 $y = y_{0}$ 处的导数.

二元函数当固定其中一个自变量时，它对另一个自变量的导数称为该函数的偏导数，

# 定义 (2)

设函数 $z = f(x,y),(x,y)\in D$ ，且 $f(x,y_0)$ 在 $x_0$ 的某邻域内有定义．则当极限

$$
\lim _ {\Delta x \rightarrow 0} \frac {\Delta_ {x} z}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {f (x _ {0} + \Delta x , y _ {0}) - f (x _ {0} , y _ {0})}{\Delta x} \tag {7}
$$

存在时，称此极限为 $f$ 在点 $(x_0, y_0)$ 关于 $x$ 的偏导数，记作

$$
f _ {x} \left(x _ {0}, y _ {0}\right), \quad \text {或} \quad z _ {x} \left(x _ {0}, y _ {0}\right),   \frac {\partial f}{\partial x} \Big | _ {(x _ {0}, y _ {0})},   \frac {\partial z}{\partial x} \Big | _ {(x _ {0}, y _ {0})}.
$$

类似地可定义 f 在点 $(x_{0}, y_{0})$ 关于 y 的偏导数:

$$
\lim _ {\Delta y \rightarrow 0} \frac {\Delta_ {y} z}{\Delta y} = \lim _ {\Delta y \rightarrow 0} \frac {f (x _ {0} , y _ {0} + \Delta y) - f (x _ {0} , y _ {0})}{\Delta y}, \tag {$7^{\prime$}}
$$

记作 $f_{y}(x_{0},y_{0})$ ，或 $z_{y}(x_{0},y_{0}),\frac{\partial f}{\partial y}\Big|_{(x_0,y_0)},\frac{\partial z}{\partial y}\Big|_{(x_0,y_0)}.$

# 定义 (2)

设函数 $z = f(x,y),(x,y)\in D$ ，且 $f(x,y_0)$ 在 $x_0$ 的某邻域内有定义.则当极限

$$
\lim _ {\Delta x \rightarrow 0} \frac {\Delta_ {x} z}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {f (x _ {0} + \Delta x , y _ {0}) - f (x _ {0} , y _ {0})}{\Delta x} \tag {7}
$$

存在时, 称此极限为 $f$ 在点 $(x_0, y_0)$ 关于 $x$ 的偏导数, 记作

$$
f _ {x} \left(x _ {0}, y _ {0}\right), \quad \text {或} \quad z _ {x} \left(x _ {0}, y _ {0}\right),   \frac {\partial f}{\partial x} \Big | _ {(x _ {0}, y _ {0})},   \frac {\partial z}{\partial x} \Big | _ {(x _ {0}, y _ {0})}.
$$

类似地可定义 f 在点 $(x_{0}, y_{0})$ 关于 y 的偏导数:

$$
\lim _ {\Delta y \rightarrow 0} \frac {\Delta_ {y} z}{\Delta y} = \lim _ {\Delta y \rightarrow 0} \frac {f (x _ {0} , y _ {0} + \Delta y) - f (x _ {0} , y _ {0})}{\Delta y}, \tag {$7^{\prime$}}
$$

记作 $f_{y}(x_{0},y_{0})$ ，或 $z_{y}(x_{0},y_{0}),\left.\frac{\partial f}{\partial y}\right|_{(x_{0},y_{0})},\left.\frac{\partial z}{\partial y}\right|_{(x_{0},y_{0})}.$

注 1 这里 $\frac{\partial}{\partial x}$ , $\frac{\partial}{\partial y}$ 是专用于偏导数的符号, 与一元函数的导数符号 $\frac{d}{dx}$ 相仿, 但又有区别.
注 2 在上述定义中, f 在点 $(x_{0}, y_{0})$ 存在对 x (或 y) 的偏导数, 此时 f 至少在

$$
\{(x, y) \mid y = y _ {0}, | x - x _ {0} | <   \delta \}
$$

(或 $\{(x,y)\mid x=x_{0},\mid y-y_{0}\mid<\delta\}$ )

上必须有定义．显然，在定义域的内点处总能满足这种要求，而在界点处则往往无法考虑偏导数.

若函数 $z = f(x, y)$ 在区域 D 上每一点 $(x, y)$ 都存在对 x（或对 y）的偏导数，则得到 $z = f(x, y)$ 在 D 上对 x（或对 y）的偏导函数（也简称偏导数），记作 $f_x(x, y)$ 或 $\frac{\partial f(x, y)}{\partial x} (f_y(x, y))$ 或 $\left. \frac{\partial f(x, y)}{\partial y}\right)$ ，也可简单地写作 $f_x, z_x$ ，或 $\frac{\partial f}{\partial x}, \frac{\partial z}{\partial x} (f_y, z_y$ ，或 $\left. \frac{\partial f}{\partial y}, \frac{\partial z}{\partial y}\right)$ .

偏导数的几何意义： $z = f(x, y)$ 的几何图象通常是三维空间中的曲面，设 $P_0(x_0, y_0, z_0)$ 为此曲面上一点，其中 $z_0 = f(x_0, y_0)$ 。过点 $P_0$ 作平面 $y = y_0$ ，它与曲面相交得一曲线： $C: y = y_0, z = f(x, y)$ 。

![](images/2f925b4bb8863c45b4c0d1516c4cad0bca181b06221379a00ab6909e95268edd.jpg)

<details>
<summary>text_image</summary>

z = f(x, y)
P₀
C
O
x
α
y₀
y
z
</details>

图 17-1

偏导数 $f_{x}(x_0,y_0)$ 的几何意义为：在平面 $y = y_0$ 上，曲线 $C$ 在点 $P_0$ 处的切线与 $x$ 轴正向所成倾角 $\alpha$ 的正切，即 $f_{x}(x_0,y_0) = \tan \alpha$ .

可同样讨论偏导数 $f_{y}(x_{0}, y_{0})$ 的几何意义.

由偏导数的定义还知道, 多元函数 $f$ 对某一个自变量求偏导数, 是先把别的自变量看作常数, 变成一元函数的求导. 因此第五章中有关求导数的基本法则, 对多元函数求偏导数仍然适用.

偏导数的几何意义： $z = f(x, y)$ 的几何图象通常是三维空间中的曲面，设 $P_0(x_0, y_0, z_0)$ 为此曲面上一点，其中 $z_0 = f(x_0, y_0)$ 。过点 $P_0$ 作平面 $y = y_0$ ，它与曲面相交得一曲线： $C: y = y_0, z = f(x, y)$ 。

![](images/7b766d47d08c04c5dcb332e973661e105e7710981b4d77d814d1d6dec7db12e1.jpg)

<details>
<summary>text_image</summary>

z = f(x, y)
P₀
C
O
x
α
y₀
y
z
</details>

图 17-1

偏导数 $f_{x}(x_0,y_0)$ 的几何意义为：在平面 $y = y_0$ 上，曲线 $C$ 在点 $P_0$ 处的切线与 $x$ 轴正向所成倾角 $\alpha$ 的正切，即 $f_{x}(x_0,y_0) = \tan \alpha$ .

可同样讨论偏导数 $f_{y}(x_{0}, y_{0})$ 的几何意义.

由偏导数的定义还知道, 多元函数 $f$ 对某一个自变量求偏导数, 是先把别的自变量看作常数, 变成一元函数的求导. 因此第五章中有关求导数的基本法则, 对多元函数求偏导数仍然适用.

偏导数的几何意义： $z = f(x, y)$ 的几何图象通常是三维空间中的曲面，设 $P_0(x_0, y_0, z_0)$ 为此曲面上一点，其中 $z_0 = f(x_0, y_0)$ 。过点 $P_0$ 作平面 $y = y_0$ ，它与曲面相交得一曲线： $C: y = y_0, z = f(x, y)$ 。

![](images/c652b1eb454e2ec761986188661f07effa6537f35310c7998aa6bc279cba81aa.jpg)

<details>
<summary>text_image</summary>

z = f(x, y)
P₀
C
O
x
α
y₀
y
z
</details>

图 17-1

偏导数 $f_{x}(x_0,y_0)$ 的几何意义为：在平面 $y = y_0$ 上，曲线 $C$ 在点 $P_0$ 处的切线与 $x$ 轴正向所成倾角 $\alpha$ 的正切，即 $f_{x}(x_0,y_0) = \tan \alpha$ .

可同样讨论偏导数 $f_{y}(x_{0}, y_{0})$ 的几何意义.

由偏导数的定义还知道, 多元函数 $f$ 对某一个自变量求偏导数, 是先把别的自变量看作常数, 变成一元函数的求导. 因此第五章中有关求导数的基本法则, 对多元函数求偏导数仍然适用.

# 例 (2)

求函数 $f(x,y)=x^{3}+2x^{2}y-y^{3}$ 在点 (1,3) 处关于 x 和关于 y 的偏导数.

解 先求 $x$ 的偏导数. 令 $y = 3$ , 得 $f(x, 3) = x^3 + 6x^2 - 27$ , 求它在 $x = 1$ 的导数, 则得

$$
f _ {x} (1, 3) = \left. \frac {\mathrm{d} f (x , 3)}{\mathrm{d} x} \right| _ {x = 1} = \left(3 x ^ {2} + 1 2 x\right) \Big | _ {x = 1} = 1 5.
$$

再求 $f$ 在 $(1,3)$ 处关于 $y$ 的偏导数. 为此令 $x = 1$ , 得 $f(1,y) = 1 + 2y - y^3$ , 求它在 $y = 3$ 处的导数, 又得

$$
f _ {y} (1, 3) = \left. \frac {\mathrm{d} f (1 , y)}{\mathrm{d} y} \right| _ {y = 3} = 2 - \left. 3 y ^ {2} \right| _ {y = 3} = - 2 5
$$

通常也可先分别求出关于 $x$ 和 $y$ 的偏导函数：

$$
f _ {x} (x, y) = 3 x ^ {2} + 4 x y
$$

$$
f _ {y} (x, y) = 2 x ^ {2} - 3 y ^ {2}.
$$

然后以 $(x,y)=(1,3)$ 代入，也能得到同样结果。

# 例 (3)

求函数 $z = x^{y}(x > 0)$ 的偏导数.

解 把 $z = x^{y}$ 依次看成幂函数和指数函数, 分别求得

$$
\frac {\partial z}{\partial x} = y \cdot x ^ {y - 1}, \quad \frac {\partial z}{\partial y} = x ^ {y} \ln x
$$

# 例 (4)

求三元函数 $u = \sin (x + y^2 -\mathrm{e}^z)$ 的偏导数.

解 把 $y$ 和 $z$ 看作常数, 得到

$$
\frac {\partial u}{\partial x} = \cos \left(x + y ^ {2} - \mathrm{e} ^ {z}\right);
$$

把 z, x 看作常数, 得到

$$
\frac {\partial u}{\partial y} = 2 y \cos \left(x + y ^ {2} - \mathrm{e} ^ {z}\right)
$$

把 x, y 看作常数, 得到

$$
\frac {\partial u}{\partial z} = - \mathrm{e} ^ {z} \cos \left(x + y ^ {2} - \mathrm{e} ^ {z}\right)
$$

# 可微性条件

由可微定义易知: 若 f 在点 $P_{0}(x_{0},y_{0})$ 可微, 则 f 在 $P_{0}$ 必连续. 这表明:

“连续是可微的一个必要条件.”

此外，由

$$
A = \lim _ {\Delta x \to 0} \frac {f (x _ {0} + \Delta x , y _ {0}) - f (x _ {0} , y _ {0})}{\Delta x},
$$

$$
B = \lim _ {\Delta y \to 0} \frac {f (x _ {0} , y _ {0} + \Delta y) - f (x _ {0} , y _ {0})}{\Delta y},
$$

又可得到可微的另一必要条件:

# 定理 (17.1 可微性的必要条件)

若二元函数 $f$ 在其定义域内一点 $(x_0, y_0)$ 处可微，则 $f$ 在该点关于每个自变量的偏导数都存在。此时，微分表达式 (1) 式中的

$$
A = f _ {x} \left(x _ {0}, y _ {0}\right), \quad B = f _ {y} \left(x _ {0}, y _ {0}\right).
$$

于是, 函数 $f$ 在点 $(x_0, y_0)$ 的全微分 (2) 可惟一地表示为

$$
\mathrm{d} f (x _ {0}, y _ {0}) = f _ {x} (x _ {0}, y _ {0}) \Delta x + f _ {y} (x _ {0}, y _ {0}) \Delta y.
$$

与一元函数一样, 若约定自变量的增量等于自变量的微分, 即

$$
\Delta x = d x, \Delta y = d y
$$

则全微分又可写为 $\mathrm{d}f(x_{0},y_{0})=f_{x}(x_{0},y_{0})\mathrm{d}x+f_{y}(x_{0},y_{0})\mathrm{d}y.$

若函数 $f$ 在区域 $D$ 的每一点 $(x,y)$ 都可微, 则称函数 $f$ 在区域 $D$ 上可微, 且 $f$ 在 $D$ 上的全微分为

$$
\mathrm{d} f (x, y) = f _ {x} (x, y) \mathrm{d} x + f _ {y} (x, y) \mathrm{d} y. \tag {8}
$$

定理 17.1 的应用: 对于函数 $f(x,y)=\sqrt{x^{2}+y^{2}}$ ，由于 $f(x,0)=|x|$ ， $f(0,y)=|y|$ ，它们分别在 x=0 与 y=0 都不可导，即 $f_{x}(0,0)$ 与 $f_{y}(0,0)$ 都不存在，故 $f(x,y)$ 在点 $(0,0)$ 不可微.

例 (5)

考察函数 $f(x,y) = \left\{ \begin{array}{cc} \frac{xy}{\sqrt{x^2 + y^2}}, & x^2 + y^2 \neq 0, \\ 0, & x^2 + y^2 = 0 \end{array} \right.$ 在原点的可微性.

解 按偏导数的定义先求出

$$
f _ {x} (0, 0) = \lim _ {\Delta x \rightarrow 0} \frac {f (\Delta x , 0) - f (0 , 0)}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {0 - 0}{\Delta x} = 0;
$$

同理可得 $f_{y}(0,0)=0$ .

若 $f$ 在原点可微，则

$$
\begin{array}{l} f (0 + \Delta x, 0 + \Delta y) - f (0, 0) - [ f _ {x} (0, 0) \Delta x + f _ {y} (0, 0) \Delta y ] \\ = \frac {\Delta x \Delta y}{\sqrt {\Delta x ^ {2} + \Delta y ^ {2}}} \\ \end{array}
$$

应是 $\rho = \sqrt{\Delta x^2 + \Delta y^2}$ 的高阶无穷小量. 然而极限 $\lim_{\rho \to 0} \frac{\Delta x \Delta y}{\Delta x^2 + \Delta y^2}$ 却不存在 (第十六章 §2 例3), 故此 $f(x, y)$ 在原点不可微.

以前知道，一元函数可微与存在导数是等价的.

而这个例子说明：对于多元函数，偏导数即使都存在，该函数也不一定可微.

还需要添加哪些条件, 才能保证函数可微呢?

# 定理 (定理 17.2 (可微的充分条件))

若函数 $z = f(x,y)$ 在点 $P_0(x_0,y_0)$ 的某邻域内存在偏导数 $f_{x}$ 与 $f_{y}$ , 且它们在点 $P_0$ 连续, 则 $f$ 在点 $P_0$ 可微.

# 证 第一步 把全增量 $\Delta z$ 写作

$$
\begin{array}{l} \Delta z = f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right) \\ = [ f (x _ {0} + \Delta x, y _ {0} + \Delta y) - f (x _ {0}, y _ {0} + \Delta y) ] \\ + \left[ f (x _ {0}, y _ {0} + \Delta y) - f (x _ {0}, y _ {0}) \right]. \\ \end{array}
$$

在第一个方括号里的是函数 $f(x, y_{0} + \Delta y)$ 关于 x 的增量；在第二个括号里的是函数 $f(x_{0}, y)$ 关于 y 的增量.

第二步 对它们分别应用一元函数的拉格朗日中值定理, 则 $\exists\theta_{1},\theta_{2}\in(0,1)$ , 使得

$$
\Delta z = f _ {x} \left(x _ {0} + \theta_ {1} \Delta x, y _ {0} + \Delta y\right) \Delta x + f _ {y} \left(x _ {0}, y _ {0} + \theta_ {2} \Delta y\right) \Delta y \tag {9}
$$

第三步 由于 $f_{x}, f_{y}$ 在点 $(x_{0}, y_{0})$ 连续，因此有

$$
f _ {x} \left(x _ {0} + \theta_ {1} \Delta x, y _ {0} + \Delta y\right) = f _ {x} \left(x _ {0}, y _ {0}\right) + \alpha , \tag {10}
$$

$$
f _ {y} \left(x _ {0}, y _ {0} + \theta_ {2} \Delta y\right) = f _ {y} \left(x _ {0}, y _ {0}\right) + \beta , \tag {11}
$$

其中当 $(\Delta x, \Delta y) \to (0, 0)$ 时, $\alpha \to 0, \beta \to 0$ .

第四步 将 (10), (11) 代入 (9) 式,

$$
\Delta z = f _ {x} \left(x _ {0} + \theta_ {1} \Delta x, y _ {0} + \Delta y\right) \Delta x + f _ {y} \left(x _ {0}, y _ {0} + \theta_ {2} \Delta y\right) \Delta y. \tag {9}
$$

得到

$$
\Delta z = f _ {x} (x _ {0}, y _ {0}) \Delta x + f _ {y} (x _ {0}, y _ {0}) \Delta y + \alpha \Delta x + \beta \Delta y.
$$

由可微定义的等价式 (4), 便知 f 在点 $(x_{0}, y_{0})$ 可微.

![](images/ace23ea77dff41bfb0b09197301f2842ddff02d4022776654ba00010b190e1fe.jpg)

定理 17.2 的应用 容易验证例 2 中的函数

$$
f (x, y) = x ^ {3} + 2 x ^ {2} y - y ^ {3}
$$

满足定理 17.2 的条件, 故在点 $(1,3)$ 可微 (且在 $R^{2}$ 上处处可微);

例 3 中的函数 $z = x^{y}$ 在 $\{(x, y) \mid x > 0, -\infty < y < +\infty\}$ 上满足定理 17.2 的条件，也在其定义域上可微；

例4中的函数 $u = \sin (x + y^2 - e^z)$ 在 $\mathbb{R}^3$ 上同样可微.

# 注意 偏导数连续并不是可微的必要条件, 例如

$$
f (x, y) = \left\{ \begin{array}{c l} (x ^ {2} + y ^ {2}) \sin \frac {1}{\sqrt {x ^ {2} + y ^ {2}}}, & x ^ {2} + y ^ {2} \neq 0 \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

证明 由于 $\lim_{(x,y)\to (0,0)}(x^2 +y^2)\sin \frac{1}{\sqrt{x^2 + y^2}} = 0 = f(0,0)$ ，所以 $f(x,y)$ 在点 $(0,0)$ 连续.

当 $x^{2} + y^{2} = 0$ 时

$$
\lim _ {\Delta x \rightarrow 0} \frac {f (0 + \Delta x , 0) - f (0 , 0)}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \Delta x \sin \frac {1}{| \Delta x |} = 0 = f _ {x} (0, 0)
$$

当 $x^{2} + y^{2} \neq 0$ 时

$$
f _ {x} (x, y) = 2 x \sin \frac {1}{\sqrt {x ^ {2} + y ^ {2}}} - \frac {x}{\sqrt {x ^ {2} + y ^ {2}}} \cos \frac {1}{\sqrt {x ^ {2} + y ^ {2}}}
$$

而 $\lim_{(x,y)\to(0,0)}2x\sin\frac{1}{\sqrt{x^{2}+y^{2}}}=0,\quad\lim_{(x,y)\to(0,0)}\frac{x}{\sqrt{x^{2}+y^{2}}}\cos\frac{1}{\sqrt{x^{2}+y^{2}}}$ 不存在(可考察 y=0 情况).

因此， $\lim_{(x,y)\to(0,0)}f_{x}(x,y)$ 不存在，从而 $f_{x}(x,y)$ 在点 $(0,0)$ 不连续.

同理可证 $f_{y}(x,y)$ 在点 $(0,0)$ 不连续. 然而

$$
\begin{array}{l} \lim _ {(\Delta x, \Delta y) \rightarrow (0, 0)} \frac {\Delta f - f _ {x} (0 , 0) \Delta x - f _ {y} (0 , 0) \Delta y}{\sqrt {\Delta x ^ {2} + \Delta y ^ {2}}} \\ = \lim _ {(\Delta x, \Delta y) \rightarrow (0, 0)} \frac {\Delta x ^ {2} + \Delta y ^ {2}}{\sqrt {\Delta x ^ {2} + \Delta y ^ {2}}} \sin \frac {1}{\sqrt {\Delta x + \Delta y}} = 0 \\ \end{array}
$$

所以 f 在点 $(0,0)$ 可微.

若 $f(x,y)$ 的偏导数 $f_{x}$ 与 $f_{y}$ 在点 $(x_{0},y_{0})$ 都连续，则称 f 在点 $(x_{0},y_{0})$ 连续可微.

在定理 17.2 证明过程中出现的 (9) 式, 实际上是二元函数的一个中值公式, 将它重新写成定理如下:

# 定理 (17.3)

设函数 f 在点 $(x_{0}, y_{0})$ 的某邻域内存在偏导数，若 $(x, y)$ 属于该邻域，则存在

$$
\xi = x _ {0} + \theta_ {1} (x - x _ {0}), \quad \eta = y _ {0} + \theta_ {2} (y - y _ {0}), \quad 0 <   \theta_ {1}, \theta_ {2} <   1
$$

使得

$$
f (x, y) - f \left(x _ {0}, y _ {0}\right) = f _ {x} (\xi , y) \left(x - x _ {0}\right) + f _ {y} \left(x _ {0}, \eta\right) \left(y - y _ {0}\right) \tag {12}
$$

# 例：某年小考题

# 四、（18分）证明题

1、（9分）设 $u(x,y) = \left\{ \begin{array}{cc}xy\sin \frac{1}{\sqrt{x^2 + y^2}} & x^2 +y^2\neq 0\\ 0 & x^2 +y^2 = 0 \end{array} \right.$

(1) 求 $u_{x}(0,0)$ , $u_{y}(0,0)$ ;

（2）证明： $u_{x}(x,y),u_{y}(x,y)$ 在 $(0,0)$ 处不连续；  
（3）证明：函数 $u(x,y)$ 在 $(0,0)$ 点可微。

# 解答：某年小考题

四.证明.

$$
\lim _ {x \to 0} u _ {x} (0, 0) = \lim _ {x \to 0} \frac {u (x , 0) - u (0 , 0)}{x} = \lim _ {x \to 0} \frac {0}{x} = 0
$$

$$
u _ {y} (0, 0) = 0.
$$

(2) 变 $(x,y)\neq(0,0)$ 时.

$$
u _ {x} (x, y) = y \sin \frac {1}{\sqrt {x ^ {2} + y ^ {2}}} - x ^ {2} y \cos \frac {1}{\sqrt {x ^ {2} + y ^ {2}}} \frac {1}{(x ^ {2} + y ^ {2}) ^ {\frac {3}{2}}}
$$

$$
u _ {y} (x, y) = x \sin \frac {1}{\sqrt {x ^ {2} + y ^ {2}}} - \frac {x y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {3 / 2}} \cos \frac {1}{\sqrt {x ^ {2} + y ^ {2}}}
$$

令 $x = r\cos \theta$ $y = r\sin \theta$

$$
\lim _ {(x, y) \to (0, 0)} u _ {x} (x, y) = \lim _ {y \to 0 ^ {+}} [ y \sin \theta \sin \frac {1}{r} - \cos^ {2} \theta \sin \theta a b \frac {1}{r} ]
$$

不存在，

同理 $\lim_{(x,y)\to(0,0)}u_{y}(x,y)$ 不存在.

一反 $U_{x}(x,y)$ . $U_{y}(x,y)$ 在 $(0,0)$ 处不连续.

# 解答：某年小考题

$$
\begin{array}{r l}{\lim _ {\sqrt {x ^ {2} + y ^ {2}} \rightarrow 0 +} \frac {u (x , y) - u (0 , 0) - u _ {x} (0 , 0) \Delta x - u _ {y} (0 , 0) \Delta y}{\sqrt {x ^ {2} + y ^ {2}}}}\\&{= \lim _ {r \rightarrow 0 +} \frac {r ^ {2} \cos \theta \sin \theta \sin \frac {1}{r}}{r} = 0.}\end{array}
$$

故 $u(x,y)$ 在 $(0,0)$ 处可微.

# 作业

p.119

1 单、9

# 可微性的几何意义及应用

一元函数 $y = f(x)$ 可微, 在几何上反映为曲线存在不平行于 $y$ 轴的切线. 对于二元函数而言, 可微性则反映为曲面与其切平面之间的类似关系. 为此需要先给出切平面的定义, 这可以从切线定义中获得启发.

在第五章 §1 中, 我们曾把平面曲线 $S$ 在其上某一点 $P(x_0, y_0)$ 的切线 $PT$ 定义为: 过点 $P$ 的割线 $PQ$ 当 $Q$ 沿 $S$ 趋近 $P$ 时的极限位置 (如果存在的话).

这时 $PQ$ 与 $PT$ 的夹角 $\varphi$ 也将随 $Q \to P$ 而趋于零 (参见图17-2). 用 $h$ 和 $d$ 分别表示点 $Q$ 到直线 $PT$ 的距离和点 $Q$ 到点 $P$ 的距离, 由于

$$
\sin \varphi = \frac {h}{d}
$$

因此当 $Q$ 沿 $S$ 趋于 $P$ 时, $\varphi \rightarrow 0$ 等同于 $\frac{h}{d} \rightarrow 0$ . 仿照这个想法, 我们引进曲面 $S$ 在点 $P$ 的切平面的定义 (参见图17-3).

![](images/a703e569c9a2730e6015443542a9978a41c4aed9579d950ad859b6013998b274.jpg)

<details>
<summary>text_image</summary>

S
Q
h
d
T
P
φ
</details>

# 定义 (3)

设曲面 $S$ 上一点 $P, \Pi$ 为通过点 $P$ 的一个平面, $S$ 上的动点 $Q$ 到定点 $P$ 和到平面 $\Pi$ 距离分别记为 $d$ 和 $h$ . 当 $Q$ 在 $S$ 上以任意方式趋近于 $P$ 时, 恒有

$$
\frac {h}{d} \rightarrow 0,
$$

则称 $\Pi$ 为曲面 S 在点 P 的切平面, 称 P 为切点.

![](images/dfc1597afb051e1830384e73b8a50ae15c7bd5a134b6506875e03c26f174cc4b.jpg)

<details>
<summary>text_image</summary>

z
P
Π
d
h
S
O
Q
x
y
</details>

图17-3

# 定理 (17.4)

曲面 $z = f(x,y)$ 在点 $P(x_0,y_0,f(x_0,y_0))$ 存在不平行于 $z$ 轴的切平面的充要条件是：函数 $f$ 在点 $P_0(x_0,y_0)$ 可微.

证（充分性）若函数 f 在 $P_{0}$ 可微，由定义知道

$$
z - z _ {0} = f _ {x} (x _ {0}, y _ {0}) (x - x _ {0}) + f _ {y} (x _ {0}, y _ {0}) (y - y _ {0}) + o (\rho),
$$

其中 $z_{0}=f\left(x_{0},y_{0}\right),\rho=\sqrt{\left(x-x_{0}\right)^{2}+\left(y-y_{0}\right)^{2}}.$

现在讨论过点 $P(x_{0}, y_{0}, f(x_{0}, y_{0}))$ 的平面 $\Pi$ :

$$
Z - z _ {0} = f _ {x} \left(x _ {0}, y _ {0}\right) \left(X - x _ {0}\right) + f _ {y} \left(x _ {0}, y _ {0}\right) \left(Y - y _ {0}\right),
$$

其中 X, Y, Z 是平面上点的流动坐标.

下面证明它就是曲面 $z = f(x, y)$ 在点 P 的切平面.

由于 $S$ 上动点 $Q(x,y,z)$ 到 $\Pi$ 的距离为

$$
h = \frac {\left| z - z _ {0} - f _ {x} \left(x _ {0} , y _ {0}\right) \left(x - x _ {0}\right) - f _ {y} \left(x _ {0} , y _ {0}\right) \left(y - y _ {0}\right) \right|}{\sqrt {1 + f _ {x} ^ {2} \left(x _ {0} , y _ {0}\right) + f _ {y} ^ {2} \left(x _ {0} , y _ {0}\right)}}
$$

$$
= \frac {| o (\rho) |}{\sqrt {1 + f _ {x} ^ {2} (x _ {0} , y _ {0}) + f _ {y} ^ {2} (x _ {0} , y _ {0})}},
$$

P 到 Q 的距离为

$$
d = \sqrt {(x - x _ {0}) ^ {2} + (y - y _ {0}) ^ {2} + (z - z _ {0}) ^ {2}} \geq \rho ,
$$

$$
\frac {h}{d} <   \frac {h}{\rho} = \frac {| o (\rho) |}{\rho} \cdot \frac {1}{\sqrt {1 + f _ {x} ^ {2} (x _ {0} , y _ {0}) + f _ {y} ^ {2} (x _ {0} , y _ {0})}} \rightarrow 0
$$

因此, 由 $\frac{h}{d} \geq 0$ , 及 $\rho \rightarrow 0$ , 根据定义3, 平面II即为曲面 $z = f(x, y)$ 在点 $P$ 的切平面.

\*(必要性) 若曲面 $z = f(x, y)$ 在点 $P$ 存在不平行于 $z$ 轴的切平面

$$
Z - z _ {0} = A (X - x _ {0}) + B (Y - y _ {0}).
$$

第一步 设 $Q(x,y,z)$ 是曲面上任意一点, 由 Q 到这个平面的距离为

$$
h = \frac {| z - z _ {0} - A (x - x _ {0}) - B (y - y _ {0}) |}{\sqrt {1 + A ^ {2} + B ^ {2}}}.
$$

令 $\Delta x = x - x_0, \Delta y = y - y_0, \Delta z = z - z_0$ ，则 $\rho = \sqrt{\Delta x^2 + \Delta y^2}, d = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$ . 由切平面的定义知道，当 $Q \to P$ 时，有 $\frac{h}{d} \to 0$ .

因此对于充分接近的 P 与 Q，有

$$
{\frac {h}{d}} = {\frac {| \Delta z - A \Delta x - B \Delta y |}{d {\sqrt {1 + A ^ {2} + B ^ {2}}}}} <   {\frac {1}{2 {\sqrt {1 + A ^ {2} + B ^ {2}}}}},
$$

由此得

$$
\left| \Delta z - A \Delta x - B \Delta y \right| <   \frac {d}{2} = \frac {1}{2} \sqrt {\rho^ {2} + \Delta z ^ {2}}.
$$

第二步 分析: 要证明 f 在点 $P_{0}(x_{0}, y_{0})$ 可微, 事实上就是需证

$$
\Delta z - (A \Delta x + B \Delta y) = o (\rho)
$$

$$
\text { ratio } \stackrel {{\text { def }}} {{=}} \frac {| \Delta z - (A \Delta x + B \Delta y) |}{\rho}
$$

由于 $= \frac{|\Delta z - A\Delta x - B\Delta y|}{d\sqrt{1 + A^2 + B^2}}\times \left(\frac{d}{\rho}\right)\times \sqrt{1 + A^2 + B^2}$

$$
= \left(\frac {h}{d}\right) \times \left(\frac {d}{\rho}\right) \times \sqrt {1 + A ^ {2} + B ^ {2}},
$$

因此，若能证得当 $\rho$ 充分小时， $d/\rho$ 为一有界量，则有 $\lim_{\rho\to0}$ ratio = 0.

第三步 先证 $\frac{|\Delta z|}{\rho}$ 是有界量: 由 $|a| - |b| \leq |a - b|$ 可推得 $|\Delta z| - |A||\Delta x| - |B||\Delta y|$

$$
<   \frac {1}{2} \sqrt {\rho^ {2} + \Delta z ^ {2}} \leq \frac {1}{2} (\rho + | \Delta z |),
$$

故有

$$
\begin{array}{l} \frac {1}{2} | \Delta z | <   | A | | \Delta x | + | B | | \Delta y | + \frac {1}{2} \rho , \\ \frac {| \Delta z |}{\rho} <   2 \left(| A | \frac {| \Delta x |}{\rho} + | B | \frac {| \Delta y |}{\rho}\right) + 1 \\ \leq 2 (| A | + | B |) + 1. \\ \end{array}
$$

第四步 再证 $\frac{d}{\rho}$ 是有界量：由上式进一步可得

$$
\begin{array}{l} \frac {d}{\rho} = \frac {\sqrt {\rho^ {2} + \Delta z ^ {2}}}{\rho} = \sqrt {1 + \left(\frac {\Delta z}{\rho}\right) ^ {2}} \\ \leq 1 + \frac {\Delta z}{\rho} <   2 (| A | + | B | + 1). \\ \end{array}
$$

根据第二步的分析, 这就证得在点 $P_{0}(x_{0}, y_{0})$ 可微.

定理 17.4 说明: 函数在点 $P_{0}(x_{0},y_{0})$ 可微, 则曲面 $z=f(x,y)$ 在点 $P(x_{0},y_{0},z_{0})$ 处的切平面方程为

$$
z - z _ {0} = f _ {x} \left(x _ {0}, y _ {0}\right) \left(x - x _ {0}\right) + f _ {y} \left(x _ {0}, y _ {0}\right) \left(y - y _ {0}\right). \tag {13}
$$

过切点 $P$ 与切平面垂直的直线称为曲面在点 $P$ 的法线. 由切平面方程知道, 法向量为

$$
\vec {n} = \pm \left(f _ {x} \left(x _ {0}, y _ {0}\right), f _ {y} \left(x _ {0}, y _ {0}\right), - 1\right),
$$

于是过切点 $P$ 的法线方程为

$$
\frac {x - x _ {0}}{f _ {x} \left(x _ {0} , y _ {0}\right)} = \frac {y - y _ {0}}{f _ {y} \left(x _ {0} , y _ {0}\right)} = \frac {z - z _ {0}}{- 1}. \tag {14}
$$

二元函数全微分的几何意义：当自变量 $(x, y)$ 由 $(x_0, y_0)$ 变为 $(x_0 + \Delta x, y_0 + \Delta y)$ 时，函数 $z = f(x, y)$ 的增量 $\Delta z$ 是 $z$ 轴方向上的一段 $NQ$ ; 而在点 $(x_0, y_0)$ 的全微分

$$
\mathrm{d} z = f _ {x} \left(x _ {0}, y _ {0}\right) \Delta x + f _ {y} \left(x _ {0}, y _ {0}\right) \Delta y
$$

则是切平面 $PM_{1}MM_{2}$ 上相应的那一段增量 NM.

于是, $\Delta z$ 与 $\mathrm{d}z$ 之差是 $MQ$ 那一段, 它的长度将随着 $\rho \rightarrow 0$ 而趋于零, 而且是较 $\rho$ 高阶的无穷小量.

![](images/ba20683d37c832829050bd92089bdbf3c3fc19f0a400aebba7768fa852c8f84f.jpg)

<details>
<summary>text_image</summary>

z
S
Q
Q₁
Π
M
M₂
N₁
P
N
O
(x₀,y₀)
(x₀+Δx,y₀+Δy)
y
x
</details>

图17-4

# 例 (6)

试求抛物面 $z = ax^{2} + by^{2}$ 在点 $P(x_0,y_0,z_0)$ 处的切平面方程与法线方程

解 $f_{x}(x_{0},y_{0})=2ax_{0},f_{y}(x_{0},y_{0})=2by_{0}$ ，点 P 处的切平面方程为

$$
z - z _ {0} = 2 a x _ {0} (x - x _ {0}) + 2 b y _ {0} (y - y _ {0}).
$$

又因 $z_0 = ax_0^2 + by_0^2$ ，所以它可化简为

$$
2 a x _ {0} x + 2 b y _ {0} y - z - z _ {0} = 0.
$$

由公式 (14), 在点 $M$ 处的法线方程为

$$
{\frac {x - x _ {0}}{2 a x _ {0}}} = {\frac {y - y _ {0}}{2 b y _ {0}}} = {\frac {z - z _ {0}}{- 1}}.
$$

用近似公式 (3)

$$
f (x, y) \approx f \left(x _ {0}, y _ {0}\right) + f _ {x} \left(x _ {0}, y _ {0}\right) \Delta x + f _ {y} \left(x _ {0}, y _ {0}\right) \Delta y
$$

进行近似计算的例

例 (7)

求 $1.08^{3.96}$ 的近似值.

解 设 $f(x,y)=x^{y}$ ，并令 $x_{0}=1, y_{0}=4, \Delta x=0.08, \Delta y=-0.04$ 。由公式 (3)，有

$$
\begin{array}{l} 1. 0 8 ^ {3. 9 6} = f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) \\ \approx f (1, 4) + f _ {x} (1, 4) \Delta x + f _ {y} (1, 4) \Delta y \\ = 1 + 4 \times 0. 0 8 + 1 ^ {4} \times \ln 1 \times (- 0. 0 4) = 1. 3 2. \\ \end{array}
$$

# 例 (8)

应用公式 $S = \frac{1}{2} ab \sin C$ 计算某三角形的面积, 现测得 a = 12.50, b = 8.30, $C = 30^{\circ}$ . 若测量 a, b 的误差为 $\pm 0.01$ , 测量 C 的误差为 $\pm 0.1^{\circ}$ ,

试求用此公式计算三角形面积时的绝对误差限和相对误差限.

解 依题意, 测量 a, b, C 的绝对误差限分别为

$$
| \Delta a | = 0. 0 1, | \Delta b | = 0. 0 1, | \Delta C | = 0. 1 ^ {\circ} = \frac {\pi}{1 8 0 0}.
$$

由于

$$
\begin{array}{l} {| \Delta S |} \approx {| \mathbf {d} S | = \left| \frac {\partial S}{\partial a} \Delta a + \frac {\partial S}{\partial b} \Delta b + \frac {\partial S}{\partial C} \Delta C \right|} \\ \leq \left| \frac {\partial S}{\partial \boldsymbol {a}} \right| | \Delta a | + \left| \frac {\partial S}{\partial b} \right| | \Delta b | + \left| \frac {\partial S}{\partial C} \right| | \Delta C | \\ { = } { \frac { 1 } { 2 } | b \sin C | \cdot | \Delta a | + \frac { 1 } { 2 } | a \sin C | \cdot | \Delta b | + \frac { 1 } { 2 } | a b \cos C | \cdot | \Delta C | , } \\ \end{array}
$$

因此将各数据代入上式, 即得 S 的绝对误差限为

$$
| \Delta S | \approx 0. 1 3.
$$

又因

$$
S = \frac {1}{2} a b \sin C = \frac {1}{2} \times 1 2. 5 0 \times 8. 3 0 \times \frac {1}{2} \approx 2 5. 9 4,
$$

所以 S 的相对误差限为

$$
\left| \frac {\Delta S}{S} \right| \approx \frac {0 . 1 3}{25. 9 4} \approx 0. 5
$$

# ◎13. 计算近似值：

(1) $1.002 \times 2.003^{2} \times 3.004^{3}$ ; (2) $\sin 29^{\circ} \times \tan 46^{\circ}$ .

分析 利用近似公式 $\Delta f \approx \mathrm{d}f$ ，为了使公式有效并易于计算，应适当选取 $P_0$ ，使 $P_0$ 处的函数值和偏导数值都易于计算。并要使 $|\Delta x|$ 、 $|\Delta y|$ 和 $|\Delta z|$ 尽量小，一般要比1小得多，否则误差较大。

解 （1）选函数 $f(x,y,z)=xy^{2}z^{3}, P_{0}(x_{0},y_{0},z_{0})=(1,2,3), \Delta x=0.002, \Delta y=0.003, \Delta z=0.004.$ 于是

$$
\begin{array}{l} f _ {x} (1, 2, 3) = y ^ {2} x ^ {3} \mid_ {(1, 2, 3)} = 1 0 8, f _ {y} (1, 2, 3) = 2 x y z ^ {3} \mid_ {(1, 2, 3)} = 1 0 8, f _ {z} (1, 2, 3) = 3 x y ^ {2} z ^ {2} \\ \mid_ {(1, 2, 3)} = 1 0 8 \end{array}
$$

故 $f(1.002,2.003,3.004)$

$$
\begin{array}{l} \approx f (1, 2, 3) + f _ {x} (1, 2, 3) \Delta x + f _ {y} (1, 2, 3) \Delta y + f _ {z} (1, 2, 3) \Delta z \\ = 1 0 8 + 1 0 8 \times 0. 0 0 2 + 1 0 8 \times 0. 0 0 3 + 1 0 8 \times 0. 0 0 4 \\ = 1 0 8. 9 7 2 \\ \end{array}
$$

即 $1.002 \times 2.003^{2} \times 3.004^{3} = 108.972$

# 总结

1. 已知函数的连续性、偏导数的存在性、可微性和偏导数的连续性之间有如下关系：

![](images/0edb940e3fc7d4ac49cb445078827b2d16b6447addefd15a2aebbbcd47ed7e77.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["偏导数连续"] --> B["可微"]
    B --> C["连续"]
    B --> D["偏导数存在"]
    C <--> D
```
</details>

# 试举出能分别满足如下要求的函数 $f(x,y)$

(i) 在点 $(0,0)$ 处连续，但不存在偏导数；  
(ii) 在点 $(0,0)$ 处不连续，但存在偏导数；  
(iii) 在点 $(0,0)$ 处连续, 存在偏导数, 但不可微;  
- (iv) 在点 $(0,0)$ 处可微，但偏导数不连续.

# 2. 可微性定义中, (1) 式与 (4) 式为何是等价的?

$$
\Delta z = f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right) = A \Delta x + B \Delta y + o (\rho), \tag {1}
$$

$$
\Delta z = A \Delta x + B \Delta y + \alpha \Delta x + \beta \Delta y, \tag {4}
$$

# 作业

P. 120

10.

13

# 重要内容回顾

1. 全微分，偏导数，偏导数的几何意义；  
2. 可微性与偏导数的关系；  
3. 可微性的几何意义；  
4. 可微的充要条件;  
5. 利用全微分近似计算.

# 补充例题

例1 讨论函数 $f(x,y)=\left\{\begin{aligned}&\frac{1-\mathrm{e}^{x(x^{2}+y^{2})}}{x^{2}+y^{2}},&x^{2}+y^{2}\neq0,\\ &0,&x^{2}+y^{2}=0\end{aligned}\right.$

在 $(0,0)$ 处的连续性和可微性.

解 (1) 连续性.

当x=0时，显然有 $\lim_{(x,y)\to(0,0)}f(x,y)=0=f(0,0)$ ;

当 $x \neq 0$ 时，有 $\lim_{(x,y) \to (0,0)} f(x,y) = \lim_{(x,y) \to (0,0)} \frac{1 - e^{x(x^2 + y^2)}}{x^2 + y^2}$

$$
= \lim _ {(x, y) \rightarrow (0, 0)} \frac {1 - \mathrm{e} ^ {x \left(x ^ {2} + y ^ {2}\right)}}{x \left(x ^ {2} + y ^ {2}\right)} \cdot x = 0
$$

$$
\mathrm{e} ^ {x} - 1 \sim x (x \rightarrow 0).
$$

(2) 可微性. 容易计算出:

$$
f _ {x} (0, 0) = \lim _ {x \to 0} \frac {f (x , 0) - f (0 , 0)}{x} = \lim _ {x \to 0} \frac {1 - \mathrm{e} ^ {- x ^ {3}}}{x ^ {3}} = - 1;
$$

$$
f _ {y} (0, 0) = \lim _ {x \rightarrow 0} \frac {f (0 , y) - f (0 , 0)}{y} = \lim _ {x \rightarrow 0} \frac {0}{y} = 0.
$$

于是

$$
\begin{array}{l} \lim_{\substack{x\to 0\\ y\to 0}}\frac{f(x,y) - f(0,0) - f_{x}(0,0)x - f_{y}(0,0)y}{\sqrt{x^{2} + y^{2}}} \\ = \lim_{\substack{x\to 0\\ y\to 0}}\frac{\frac{1 - \mathrm{e}^{x(x^{2} + y^{2})}}{x^{2} + y^{2}} + x}{\sqrt{x^{2} + y^{2}}} = \lim_{\substack{x\to 0\\ y\to 0}}\frac{1 + x(x^{2} + y^{2}) - \mathrm{e}^{x(x^{2} + y^{2})}}{(x^{2} + y^{2})^{\frac{3}{2}}} \\ \end{array}
$$

$$
= \lim_{\substack{x\to 0\\ y\to 0}}\frac{1 + x(x^{2} + y^{2}) - (1 + x(x^{2} + y^{2}) + \frac{1}{2}x^{2}(x^{2} + y^{2})^{2}\mathrm{e}^{\theta x(x^{2} + y^{2})})}{(x^{2} + y^{2})^{\frac{1}{2}}} \\ \theta \in (0,1),
$$

$$
= \lim_{\substack{x\to 0\\ y\to 0}}\frac{-\frac{1}{2}x^{2}(x^{2} + y^{2})^{2}\mathrm{e}^{\theta x(x^{2} + y^{2})}}{(x^{2} + y^{2})^{\frac{3}{2}}}
$$

$$
= \lim_ {\substack {x \rightarrow 0\\y \rightarrow 0}} - \frac {1}{2} x ^ {2} \left(x ^ {2} + y ^ {2}\right) ^ {\frac {1}{2}} \mathrm{e} ^ {\theta x \left(x ^ {2} + y ^ {2}\right)}
$$

$$
\mathrm{e} ^ {x} = 1 + x + \frac {\mathrm{e} ^ {\theta_ {X}}}{2} x ^ {2}
$$

$$
\lim_{\substack{x\to 0\\ y\to 0}}\frac{1 + x(x^{2} + y^{2}) - \mathrm{e}^{x(x^{2} + y^{2})}}{(x^{2} + y^{2})^{\frac{3}{2}}}
$$

例2 求函数 $u = \sqrt{x^2 + y^2 + z^2}$ 在(1, -1, 1)处的全微分. 解 先求(1, -1, 1)处的偏导数:

$$
\begin{array}{l} \left. \frac {\partial u}{\partial x} \right| _ {(1, - 1, 1)} = \left. \frac {x}{\sqrt {x ^ {2} + y ^ {2} + z ^ {2}}} \right| _ {(1, - 1, 1)} = \frac {1}{\sqrt {3}}; \\ \left. \frac {\partial u}{\partial y} \right| _ {(1, - 1, 1)} = \left. \frac {y}{\sqrt {x ^ {2} + y ^ {2} + z ^ {2}}} \right| _ {(1, - 1, 1)} = - \frac {1}{\sqrt {3}}; \\ \left. \frac {\partial u}{\partial z} \right| _ {(1, - 1, 1)} = \frac {z}{\sqrt {x ^ {2} + y ^ {2} + z ^ {2}}} \Bigg | _ {(1, - 1, 1)} = \frac {1}{\sqrt {3}}. \\ \end{array}
$$

例3 求曲面 $z = x^{2} + y^{2} - 2xy - x + 3y + 4$ 在 $(2, -3, 18)$ 处的切平面方程和法线方程.

解 因为 $\left.\frac{\partial z}{\partial x}\right|_{(2,-3,18)}=2x-2y-1\big|_{(2,-3,18)}=9;$

$$
\left. \frac {\partial z}{\partial y} \right| _ {(2, - 3, 1 8)} = 2 y - 2 x + 3 | _ {(2, - 3, 1 8)} = - 7.
$$

所以，曲面在(2,-3,18)处的法向量为 $n=(9,-7,-1)$ .
由此可得曲面在(2,-3,18)处切平面方程和法线方程:

$$
9 (x - 2) - 7 (y + 3) - (z - 1 8) = 0, \quad 9 x - 7 y - z = 2 7;
$$

$$
\frac {x - 2}{9} = \frac {y + 3}{- 7} = \frac {z - 1 8}{- 1}.
$$

例4 设 $f_{x}(x,y)$ 存在, $f_{y}(x,y)$ 在点 $(x_0,y_0)$ 连续, 证明 $f(x,y)$ 在点 $(x_0,y_0)$ 可微.

解 欲证

$$
\lim _ {\Delta x \rightarrow 0 \atop \Delta y \rightarrow 0} \frac {f (x _ {0} + \Delta x , y _ {0} + \Delta y) - f (x _ {0} , y _ {0}) - f _ {x} (x _ {0} , y _ {0}) \Delta x - f _ {y} (x _ {0} , y _ {0}) \Delta y}{\sqrt {\Delta x ^ {2} + \Delta y ^ {2}}} = 0
$$

$$
\begin{array}{l} \because f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right) - f _ {x} \left(x _ {0}, y _ {0}\right) \Delta x - f _ {y} \left(x _ {0}, y _ {0}\right) \Delta y \\ = [ f (x _ {0} + \Delta x, y _ {0} + \Delta y) - f (x _ {0} + \Delta x, y _ {0}) ] + f (x _ {0} + \Delta x, y _ {0}) \\ - f \left(x _ {0}, y _ {0}\right) - f _ {x} \left(x _ {0}, y _ {0}\right) \Delta x - f _ {y} \left(x _ {0}, y _ {0}\right) \Delta y \\ = f _ {y} \left(x _ {0} + \Delta x, y _ {0} + \theta \Delta y\right) \Delta y - f _ {y} \left(x _ {0}, y _ {0}\right) \Delta y \\ + f \left(x _ {0} + \Delta x, y _ {0}\right) - f \left(x _ {0}, y _ {0}\right) - f _ {x} \left(x _ {0}, y _ {0}\right) \Delta x, \quad 0 <   \theta <   1, \\ \end{array}
$$

于是

$$
\lim_{\substack{\Delta x\to 0\\ \Delta y\to 0}}\frac{f(x_{0} + \Delta x,y_{0} + \Delta y) - f(x_{0},y_{0}) - f_{x}(x_{0},y_{0})\Delta x - f_{y}(x_{0},y_{0})\Delta y}{\sqrt{\Delta x^{2} + \Delta y^{2}}}
$$

$$
= \lim_ {\substack {\Delta x \rightarrow 0\\\Delta y \rightarrow 0}} \frac {\Delta y}{\sqrt {\Delta x ^ {2} + \Delta y ^ {2}}} \frac {[ f _ {y} (x _ {0} + \Delta x , y _ {0} + \theta \Delta y) - f _ {y} (x _ {0}, y _ {0}) ]}{\text{极限为} 0} (0 <   \theta <   1)
$$

$$
+ \lim_{\substack{\Delta x\to 0\\ \Delta y\to 0}}\frac{\Delta x}{\sqrt{\Delta x^{2} + \Delta y^{2}}} \left[ \frac{f(x_{0} + \Delta x,y_{0}) - f(x_{0},y_{0})}{\Delta x} -f_{x}(x_{0},y_{0}) \right] \text{有界} \text{极限为} f_{x}(x_{0},y_{0})
$$

$$
= 0.
$$

# 数学分析

2025-2026 (2)

Ch. 17b

# 沈超敏

# 计算机科学与技术学院

# 第十七章 多元函数微分学

# §2 复合函数微分法

1 复合函数的求导法则  
② 复合函数的全微分

# 复合函数的求导法则

设函数

$$
x = \varphi (s, t) \text {与} y = \psi (s, t) \tag {1}
$$

定义在 st 平面的区域 D 上,

函数

$$
z = f (x, y) \tag {2}
$$

定义在 $xy$ 平面的区域 $\bar{D}$ 上. 若

$$
\{(x, y) \mid x = \varphi (s, t), y = \psi (s, t), (s, t) \in D \} \subset \bar {D},
$$

则可构成复合函数:

$$
z = F (s, t) = f (\varphi (s, t), \psi (s, t)), \quad (s, t) \in D. \tag {3}
$$

其中 (1) 为内函数, (2) 为外函数, $(x, y)$ 为中间变量, $(s, t)$ 为自变量.

下面将讨论复合函数 F 的可微性.

# 定理 (17.5)

若函数 $x = \varphi(s, t)$ , $y = \psi(s, t)$ 在点 $(s, t) \in D$ 可微, $z = f(x, y)$ 在点 $(x, y) = (\varphi(s, t), \psi(s, t))$ 可微, 则复合函数 $z = f(\varphi(s, t), \psi(s, t))$ 在点 $(s, t)$ 可微, 且关于 $s$ 与 $t$ 的偏导数分别为

$$
\begin{array}{l} \left. \frac {\partial z}{\partial s} \right| _ {(s, t)} = \left. \frac {\partial z}{\partial x} \right| _ {(x, y)} \cdot \left. \frac {\partial x}{\partial s} \right| _ {(s, t)} + \left. \frac {\partial z}{\partial y} \right| _ {(x, y)} \cdot \left. \frac {\partial y}{\partial s} \right| _ {(s, t)}, \\ \left. \frac {\partial z}{\partial t} \right| _ {(s, t)} = \left. \frac {\partial z}{\partial x} \right| _ {(x, y)} \cdot \left. \frac {\partial x}{\partial t} \right| _ {(s, t)} + \left. \frac {\partial z}{\partial y} \right| _ {(x, y)} \cdot \left. \frac {\partial y}{\partial t} \right| _ {(s, t)}. \\ \end{array}
$$

公式（4）也称为链式法则.

# 另一视角: Chain rule 看成向量的内积

$$
\begin{array}{rl}&{\frac{d}{dt}\underbrace{f(x(t),y(t))}=\frac{g_{f}}{g_{x}}\cdot\frac{dx}{dt}+\frac{g_{f}}{g_{y}}\cdot\frac{dy}{dt}}\\&{\vec{v}(t)=\begin{bmatrix}x(t)\\y(t)\end{bmatrix}}\\&{\frac{d\vec{v}}{dt}=\begin{bmatrix}dx/dt\\dy/dt\end{bmatrix}}\\&{\quad=\boxed{\nabla f\cdot\vec{v}^{\prime}(t)}\quad}\\&{\quad=\boxed{\nabla f(\vec{v}(t))\cdot\vec{v}^{\prime}(t)}}\end{array}
$$

证 由假设 $x = \varphi(s, t), y = \psi(s, t)$ 在点 $(s, t)$ 可微, 于是

$$
\Delta x = \frac {\partial x}{\partial s} \Delta s + \frac {\partial x}{\partial t} \Delta t + \alpha_ {1} \Delta s + \beta_ {1} \Delta t, \tag {5}
$$

$$
\Delta y = \frac {\partial y}{\partial s} \Delta s + \frac {\partial y}{\partial t} \Delta t + \alpha_ {2} \Delta s + \beta_ {2} \Delta t, \tag {6}
$$

其中 $(\Delta s, \Delta t) \rightarrow (0, 0)$ 时 $(\alpha_{1}, \beta_{1}, \alpha_{2}, \beta_{2}) \rightarrow (0, 0, 0, 0)$ .

又由 $z = f(x, y)$ 在点 $(x, y)$ 可微, 故有

$$
\boxed {\Delta z = \frac {\partial z}{\partial x} \Delta x + \frac {\partial z}{\partial y} \Delta y + \alpha \Delta x + \beta \Delta y,} \tag {7}
$$

其中 $(\Delta x, \Delta y) \rightarrow (0, 0)$ 时， $(\alpha, \beta) \rightarrow (0, 0)$ ，并可补充定义：当 $\Delta x = \Delta y = 0$ 时， $\alpha = \beta = 0$ .

现把 (5), (6) 两式代入 (7) 式, 得到

$$
\begin{array}{l} \Delta z = \left(\frac {\partial z}{\partial x} + \alpha\right) \Delta x + \left(\frac {\partial z}{\partial y} + \beta\right) \Delta y \\ = \left(\frac {\partial z}{\partial x} + \alpha\right) \cdot \left(\frac {\partial x}{\partial s} \Delta s + \frac {\partial x}{\partial t} \Delta t + \alpha_ {1} \Delta s + \beta_ {1} \Delta t\right) \\ + \left(\frac {\partial z}{\partial y} + \beta\right) \cdot \left(\frac {\partial y}{\partial s} \Delta s + \frac {\partial y}{\partial t} \Delta t + \alpha_ {2} \Delta s + \beta_ {2} \Delta t\right). \\ \end{array}
$$

整理后又得

$$
\Delta z = \left(\frac {\partial z}{\partial x} \cdot \frac {\partial x}{\partial s} + \frac {\partial z}{\partial y} \cdot \frac {\partial y}{\partial s}\right) \Delta s + \left(\frac {\partial z}{\partial x} \cdot \frac {\partial x}{\partial t} + \frac {\partial z}{\partial y} \cdot \frac {\partial y}{\partial t}\right) \Delta t + \bar {\alpha} \Delta s + \bar {\beta} \Delta t, \tag {8}
$$

其中

$$
\bar {\alpha} = \frac {\partial z}{\partial x} \alpha_ {1} + \frac {\partial z}{\partial y} \alpha_ {2} + \frac {\partial x}{\partial s} \alpha + \frac {\partial y}{\partial s} \beta + \alpha \alpha_ {1} + \beta \alpha_ {2}, \tag {9}
$$

$$
\bar {\beta} = \frac {\partial z}{\partial x} \beta_ {1} + \frac {\partial z}{\partial y} \beta_ {2} + \frac {\partial x}{\partial t} \alpha + \frac {\partial y}{\partial t} \beta + \alpha \beta_ {1} + \beta \beta_ {2} \tag {10}
$$

由于 $\varphi(s, t), \psi(s, t)$ 在点 $(s, t)$ 可微，因此在点 $(s, t)$ 都连续，即当 $(\Delta s, \Delta t) \to (0, 0)$ 时， $(\Delta x, \Delta y) \to (0, 0)$ . 从而 $(\alpha, \beta) \to (0, 0)$ ，以及 $(\alpha_1, \beta_1, \alpha_2, \beta_2) \to (0, 0, 0, 0)$ .

于是在 (9), (10) 两式中, 当 $(\Delta s, \Delta t) \to (0, 0)$ 时, 有 $(\bar{\alpha}, \bar{\beta}) \to (0, 0)$ .

故由 (8) 式推知复合函数 (3) 可微, 并求得 $z$ 关于 $s$ 和 $t$ 的偏导数公式 (4).

注 如果只是求复合函数 $f(\varphi(s, t), \psi(s, t))$ 关于 $s$ 或 $t$ 的偏导数，则上述定理中内函数 $x = \varphi(s, t), y = \psi(s, t)$ 只须具有关于 $s$ 或 $t$ 的偏导数就够了.

因为以 $\Delta s$ 或 $\Delta t$ 除以

$$
\Delta z = \frac {\partial z}{\partial x} \Delta x + \frac {\partial z}{\partial y} \Delta y + \alpha \Delta x + \beta \Delta y, \tag {7}
$$

两边, 然后让 $\Delta s \to 0$ 或 $\Delta t \to 0$ , 也能得到相应的结果.

但是外函数 f 的可微性假设是不能轻易省略的，

否则上述复合求导公式就不一定成立. 例如

# 例 (反例)

$$
f (x, y) = \left\{ \begin{array}{c l} \frac {x ^ {2} y}{x ^ {2} + y ^ {2}}, & x ^ {2} + y ^ {2} \neq 0 \\ 0, & x ^ {2} + y ^ {2} = 0 \end{array} \right.
$$

由 §1 习题 6 已知 $f_{x}(0,0)=f_{y}(0,0)=0$ ，但 $f(x,y)$ 在点 $(0,0)$ 不可微.

若以 $f(x,y)$ 为外函数, x=t, y=t 为内函数, 则得到以 t 为自变量的复合函数

$$
z = F (t) = f (t, t) = t / 2, \quad \therefore \frac {\mathrm{d} z}{\mathrm{d} t} \equiv \frac {1}{2}.
$$

若形式地使用法则 (4), 将得出错误结论:

$$
\begin{array}{l} \left. \frac {\mathrm{d} z}{\mathrm{d} t} \right| _ {t = 0} = \left. \frac {\partial z}{\partial x} \right| _ {(0, 0)} \cdot \left. \frac {\mathrm{d} x}{\mathrm{d} t} \right| _ {t = 0} + \left. \frac {\partial z}{\partial y} \right| _ {(0, 0)} \cdot \left. \frac {\mathrm{d} y}{\mathrm{d} t} \right| _ {t = 0} \\ = 0 \times 1 + 0 \times 1 = 0. \\ \end{array}
$$

这说明：在使用链式法则时，必须注意外函数可微这个条件.

一般地, 若 $f(u_{1},\cdots,u_{m})$ 在点 $(u_{1},\cdots,u_{m})$ 可微, 函数组

$$
u _ {k} = g _ {k} \left(x _ {1}, \dots , x _ {n}\right) (k = 1, 2, \dots , m)
$$

在点 $(x_{1},\cdots,x_{n})$ 具有对于 $x_{i}(i=1,2,\cdots,n)$ 的偏导数，则复合函数

$$
f \left(g _ {1} \left(x _ {1}, \dots , x _ {n}\right), g _ {2} \left(x _ {1}, \dots , x _ {n}\right), \dots , g _ {m} \left(x _ {1}, \dots , x _ {n}\right)\right)
$$

关于自变量 $x_{i}(i=1,2,\cdots,n)$ 的偏导数为

$$
\boxed {\frac {\partial f}{\partial x _ {i}} = \sum_ {k = 1} ^ {m} \frac {\partial f}{\partial u _ {k}} \cdot \frac {\partial u _ {k}}{\partial x _ {i}} (i = 1, 2, \dots , n)}
$$

多元函数的复合求导一般比较复杂，必须要区分哪些是中间变量，哪些是自变量，这样才能正确使用链式法则求出正确的结果.

为了便于记忆, 可以按照各变量间的复合关系, 画如图那样的树形图. 首先从因变量 $z$ 向中间变量 $x, y$ 画两个分枝, 然后再分别从中间变量 $x, y$ 向自变量 $s, t$ 画分枝, 并在每个分枝上写上对应的偏导数.

![](images/f57b5128d3cf37e5ea5ec6411a576528749fd758dabd90edec56d084f4f572f4.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    z -->|∂z/∂x| x
    z -->|∂z/∂y| y
    x -->|∂x/∂s| s
    x -->|∂x/∂t| t
    y -->|∂y/∂s| s
    y -->|∂y/∂t| t
```
</details>

例如，求 $\frac{\partial z}{\partial s}$ 时，只要把从 $z$ 到 $s$ 的每条路径上的各个偏导数相乘，然后再将这些乘积相加即得

$$
{\frac {\partial z}{\partial s}} = {\frac {\partial z}{\partial x}} {\frac {\partial x}{\partial s}} + {\frac {\partial z}{\partial y}} {\frac {\partial y}{\partial s}}
$$

类似地，考察从 z 到 t 的路径，得

$$
{\frac {\partial z}{\partial t}} = {\frac {\partial z}{\partial x}} {\frac {\partial x}{\partial t}} + {\frac {\partial z}{\partial y}} {\frac {\partial y}{\partial t}}
$$

![](images/4e4395e64c4f0dcfaea66135d1d135e6c8aa7d35b405f1d83fa5566dc3084810.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    z[" z "] --> x[" x "]
    z --> y[" y "]
    x --> s1[" ∂x/∂s "]
    x --> t1[" ∂x/∂t "]
    y --> s2[" ∂y/∂s "]
    y --> t2[" ∂y/∂t "]
```
</details>

# 例 (1)

设 $z = \ln (u^2 + v)$ ，而 $u = \mathrm{e}^{x + y^2}, v = x^2 + y$ ，试求 $\frac{\partial z}{\partial x}$ 与 $\frac{\partial z}{\partial y}$ .

解 所讨论的复合函数以 $(u, v)$ 为中间变量, $(x, y)$ 为自变量, 并满足定理 17.5 的条件. 因此由

$$
\frac {\partial z}{\partial u} = \frac {2 u}{u ^ {2} + v}, \quad \frac {\partial z}{\partial v} = \frac {1}{u ^ {2} + v},
$$

$$
\frac {\partial u}{\partial x} = \mathrm{e} ^ {x + y ^ {2}}, \quad \frac {\partial u}{\partial y} = 2 y \mathrm{e} ^ {x + y ^ {2}}, \quad \frac {\partial v}{\partial x} = 2 x, \quad \frac {\partial v}{\partial y} = 1,
$$

# 根据链式法则得到

$$
\begin{array}{l} \frac {\partial z}{\partial x} = \frac {\partial z}{\partial u} \cdot \frac {\partial u}{\partial x} + \frac {\partial z}{\partial v} \cdot \frac {\partial v}{\partial x} \\ = \frac {2 u}{u ^ {2} + v} \cdot \mathrm{e} ^ {x + y ^ {2}} + \frac {1}{u ^ {2} + v} \cdot 2 x \\ = \frac {2}{u ^ {2} + v} \cdot \left(u \mathrm{e} ^ {x + y ^ {2}} + x\right), \\ \frac {\partial z}{\partial y} = \frac {\partial z}{\partial u} \cdot \frac {\partial u}{\partial y} + \frac {\partial z}{\partial v} \cdot \frac {\partial v}{\partial y} \\ = \frac {1}{u ^ {2} + v} \cdot \left(4 u y \mathrm{e} ^ {x + y ^ {2}} + 1\right). \\ \end{array}
$$

# 例 (2)

设 $u = u(x,y)$ 可微，在极坐标变换 $x = r\cos \theta ,\pmb {y} = r\sin \theta$ 之下，证明：

$$
\left(\frac {\partial u}{\partial r}\right) ^ {2} + \frac {1}{r ^ {2}} \left(\frac {\partial u}{\partial \theta}\right) ^ {2} = \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial u}{\partial y}\right) ^ {2}.
$$

证 把 u 看作 $r, \theta$ 的复合函数 $u = u(r \cos \theta, r \sin \theta)$ ，因此有

$$
\begin{array}{l} \frac {\partial u}{\partial r} = \frac {\partial u}{\partial x} \cdot \frac {\partial x}{\partial r} + \frac {\partial u}{\partial y} \cdot \frac {\partial y}{\partial r} = \frac {\partial u}{\partial x} \cos \theta + \frac {\partial u}{\partial y} \sin \theta , \\ {\frac {\partial u}{\partial \theta}} = {\frac {\partial u}{\partial x}} \cdot {\frac {\partial x}{\partial \theta}} + {\frac {\partial u}{\partial y}} \cdot {\frac {\partial y}{\partial \theta}} = {\frac {\partial u}{\partial x}} (- r \sin \theta) + {\frac {\partial u}{\partial y}} r \cos \theta . \\ \end{array}
$$

于是

$$
\begin{array}{l} \left(\frac {\partial u}{\partial r}\right) ^ {2} + \frac {1}{r ^ {2}} \left(\frac {\partial u}{\partial \theta}\right) ^ {2} = \left(\frac {\partial u}{\partial x} \cos \theta + \frac {\partial u}{\partial y} \sin \theta\right) ^ {2} \\ + \frac {1}{r ^ {2}} \left(- \frac {\partial u}{\partial x} r \sin \theta + \frac {\partial u}{\partial y} r \cos \theta\right) ^ {2} \\ = \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial u}{\partial y}\right) ^ {2} \\ \end{array}
$$

# 例 (3)

设 $z = uv + \sin t$ ，其中 $u = \mathrm{e}^t, v = \cos t,$ 求 $\frac{\mathrm{d}z}{\mathrm{d}t}$

解 复合后仅是自变量 $t$ 的一元函数. 于是

$$
\begin{array}{l} \frac {\mathrm{d} z}{\mathrm{d} t} = \frac {\partial z}{\partial u} \frac {\mathrm{d} u}{\mathrm{d} t} + \frac {\partial z}{\partial v} \frac {\mathrm{d} v}{\mathrm{d} t} + \frac {\partial z}{\partial t} \frac {\mathrm{d} t}{\mathrm{d} t} \\ = v \mathrm{e} ^ {t} + u (- \sin t) + \cos t \\ = \mathrm{e} ^ {t} (\cos t - \sin t) + \cos t. \\ \end{array}
$$

注 上面第一个等式中，左边的 $\frac{dz}{dt}$ 是作为一元函数的复合函数对 t 求导数（又称“全导数”）；右边的 $\frac{\partial z}{\partial t}$ 是外函数（是 u, v, t 的三元函数）对 t 求偏导.

![](images/cf59952bd88e2fccf8cd1b77881dda0b40888cc3df610d4f818e49a095f9aaef.jpg)

<details>
<summary>text_image</summary>

∂z/∂u/∂v
z/∂z/∂v
∂z/∂t
u v t
∂u/∂t
∂v/∂t
t t
</details>

# 例 (4)

用多元复合微分法计算下列一元函数的导数:

(1) $y = x^{x^x}$ ;   
(2) $y = \frac{(1 + x^2)\ln x}{\sin x + \cos x}.$

解 (1) 令 $y = u^v, v = w^x, u = x, w = x$ ，从而有

$$
\begin{array}{l} \frac {\mathrm{d} y}{\mathrm{d} x} = \frac {\partial y}{\partial u} \cdot \frac {\mathrm{d} u}{\mathrm{d} x} + \frac {\partial y}{\partial v} \left[ \frac {\partial v}{\partial w} \cdot \frac {\mathrm{d} w}{\mathrm{d} x} + \frac {\partial v}{\partial x} \right] \\ = v u ^ {v - 1} + u ^ {v} \ln u [ x w ^ {x - 1} + w ^ {x} \ln w ] \\ = x ^ {x} \cdot x ^ {x ^ {x} - 1} + x ^ {x ^ {x}} \ln x [ x \cdot x ^ {x - 1} + x ^ {x} \ln x ] \\ = x ^ {x} \cdot x ^ {x ^ {x}} \left[ \frac {1}{x} + \ln x + (\ln x) ^ {2} \right] \\ \end{array}
$$

$$
y = \frac {(1 + x ^ {2}) \ln x}{\sin x + \cos x}. \tag {2}
$$

解 令 $y = \frac{vw}{u}, u = \sin x + \cos x, v = 1 + x^2, w = \ln x$ ，则有

$$
\begin{array}{l} \frac {\mathrm{d} y}{\mathrm{d} x} = \frac {\partial y}{\partial u} \cdot \frac {\mathrm{d} u}{\mathrm{d} x} + \frac {\partial y}{\partial v} \cdot \frac {\mathrm{d} v}{\mathrm{d} x} + \frac {\partial y}{\partial w} \cdot \frac {\mathrm{d} w}{\mathrm{d} x} \\ = \frac {- v w}{u ^ {2}} (\cos x - \sin x) + \frac {w}{u} \cdot 2 x + \frac {v}{u} \cdot \frac {1}{x} \\ = \frac {1}{(\sin x + \cos x) ^ {2}} \left[ (\sin x - \cos x) (1 + x ^ {2}) \ln x \right. \\ \left. + (\sin x + \cos x) \left(2 x \ln x + \frac {1 + x ^ {2}}{x}\right) \right]. \\ \end{array}
$$

由此可见，以前用“对数求导法”求一元函数导数的问题，如今可用多元复合函数的链式法则来计算.

# 例 (5\*)

设 $f(x,y)$ 为可微函数, $f(1,1)=1$ , $f_{x}(1,1)=a$ , $f_{y}(1,1)=b$ , $\varphi(x)=f(x,f(x,f(x,x)))$ , 试求 $\varphi'(1)$ .

解 令 $\varphi(x) = f(x, y)$ , $y = f(x, z)$ , $z = f(x, u)$ , $u = x$ , 则有

$$
\begin{array}{l} \varphi^ {\prime} (x) = f _ {x} + f _ {y} \cdot \frac {\mathrm{d} y}{\mathrm{d} x} = f _ {x} + f _ {y} \cdot \left(f _ {x} + f _ {z} \cdot \frac {\mathrm{d} z}{\mathrm{d} x}\right) \\ = f _ {x} + f _ {y} \cdot \left[ f _ {x} + f _ {z} \cdot \left(f _ {x} + f _ {u} \cdot \frac {\mathrm{d} u}{\mathrm{d} x}\right) \right]. \\ \end{array}
$$

由 $\frac{\mathrm{d}u}{\mathrm{d}x} = 1, f_x(1,1) = a, f_y(1,1) = f_z(1,1) = f_u(1,1) = b,$

因此 $\varphi'(1)=a+b[a+b(a+b)]=a+ab+ab^{2}+b^{3}.$

# 例 (6)

设 $u = f(x,y,z),y = \varphi (x,t),t = \psi (x,z)$ 都有一阶连续偏导数，求 $\frac{\partial u}{\partial x},\frac{\partial u}{\partial z}.$

解 代入中间变量, 得复合函数 $u = f(x, \varphi(x, \psi(x, z)), z)$ 为 x, z 的函数（见图），得到：

$$
\frac {\partial u}{\partial x} = \frac {\partial f}{\partial x} + \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial x} + \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial t} \frac {\partial \psi}{\partial x}
$$

$$
\frac {\partial u}{\partial z} = \frac {\partial f}{\partial y} \frac {\partial \varphi}{\partial t} \frac {\partial \psi}{\partial z}
$$

注意,这里用 $\frac{\partial u}{\partial x}$ 表示复合函数 $u = f(x, \varphi(x, \psi(x, z)), z)$ 对 x 的偏导数，而用 $\frac{\partial f}{\partial x}$ 表示函数 $u = f(x, y, z)$ 对第一个变量 x 的偏导数，以区别两者的不同。

![](images/79280e917d09c870e13b6173d73b5721fa00de7ecda184b064bfe4f7b06cc7b3.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["u"] --> B["∂f/∂x"]
    A --> C["∂f/∂y"]
    A --> D["z"]
    B --> E["x"]
    C --> F["y"]
    D --> G["z"]
    E --> H["x"]
    F --> I["t"]
    H --> J["∂ψ/∂x"]
    I --> K["∂ψ/∂z"]
    style A fill:#f9f,stroke:#333
    style H fill:#ccf,stroke:#333
    style I fill:#cfc,stroke:#333
```
</details>

例 (7)

设在 $\mathbb{R}^2$ 上的可微函数 $f$ 满足方程

$$
y f _ {x} (x, y) = x f _ {y} (x, y).
$$

证明：在极坐标系里 f 只是 r 的函数。

证 本题是要证明：经极坐标系变换后，f 满足

$$
\frac {\partial f}{\partial \theta} = 0.
$$

为此设 $u = f(x, y)$ , $x = r \cos \theta$ , $y = r \sin \theta$ ，则得

$$
\begin{array}{l} \frac {\partial u}{\partial \theta} = \frac {\partial u}{\partial x} \frac {\partial x}{\partial \theta} + \frac {\partial u}{\partial y} \frac {\partial y}{\partial \theta} \\ = \frac {\partial u}{\partial x} (- r \sin \theta) + \frac {\partial u}{\partial y} (r \cos \theta) \\ = - y \frac {\partial u}{\partial x} + x \frac {\partial u}{\partial y} \\ = - y \frac {\partial f}{\partial x} + x \frac {\partial f}{\partial y} = 0. \\ \end{array}
$$

从而 f 在 $R^{2}$ 上的极坐标系里与 $\theta$ 无关，于是 f 只是 r 的函数。

# 复合函数的全微分

若以 x, y 为自变量的函数 $z = f(x, y)$ 可微，其全微分为

$$
\mathrm{d} z = \frac {\partial z}{\partial x} \mathrm{d} x + \frac {\partial z}{\partial y} \mathrm{d} y. \tag {11}
$$

如果 x, y 作为中间变量，又是自变量 s, t 的可微函数

$$
x = \varphi (s, t), \quad y = \psi (s, t),
$$

则由定理 17.5 知道，复合函数 $f(\varphi(s,t),\psi(s,t))$ 是可微的，其全微分为

$$
\begin{array}{l} \mathrm{d} z = \frac {\partial z}{\partial s} \mathrm{d} s + \frac {\partial z}{\partial t} \mathrm{d} t \\ = \left(\frac {\partial z}{\partial x} \frac {\partial x}{\partial s} + \frac {\partial z}{\partial y} \frac {\partial y}{\partial s}\right) \mathrm{d} s + \left(\frac {\partial z}{\partial x} \frac {\partial x}{\partial t} + \frac {\partial z}{\partial y} \frac {\partial y}{\partial t}\right) \mathrm{d} t \tag {12} \\ = \frac {\partial z}{\partial x} (\frac {\partial x}{\partial s} \mathrm{d} s + \frac {\partial x}{\partial t} \mathrm{d} t) + \frac {\partial z}{\partial y} (\frac {\partial y}{\partial s} \mathrm{d} s + \frac {\partial y}{\partial t} \mathrm{d} t). \\ \end{array}
$$

由于 $x, y$ 又是 $(s, t)$ 的可微函数，因此同时有

$$
\mathrm{d} x = \frac {\partial x}{\partial s} \mathrm{d} s + \frac {\partial x}{\partial t} \mathrm{d} t, \quad \mathrm{d} y = \frac {\partial y}{\partial s} \mathrm{d} s + \frac {\partial y}{\partial t} \mathrm{d} t \tag {13}
$$

将 (13) 式代入 (12) 式，得到与 (11) 式完全相同的结果，这就是多元函数的一阶（全）微分形式不变性.

$$
\mathrm{d} z = \frac {\partial z}{\partial x} \mathrm{d} x + \frac {\partial z}{\partial y} \mathrm{d} y. \tag {11}
$$

$$
\mathrm{d} x = \frac {\partial x}{\partial s} \mathrm{d} s + \frac {\partial x}{\partial t} \mathrm{d} t, \quad \mathrm{d} y = \frac {\partial y}{\partial s} \mathrm{d} s + \frac {\partial y}{\partial t} \mathrm{d} t \tag {13}
$$

必须指出，在（11）式中

1) 当 $x, y$ 作为自变量时， $\mathrm{d}x$ 和 $\mathrm{d}y$ 各自独立取值：  
2) 当 $x, y$ 作为中间变量时， $\mathrm{dx}$ 和 $\mathrm{dy}$ 如 (13) 式所示，它们的值由 $s, t, \mathrm{ds}, \mathrm{dt}$ 所确定。  
利用微分形式不变性，能更有条理地计算复合函数的全微分。

# 例 (8)

设 $z = e^{xy}\sin (x + y)$ ，利用微分形式不变性计算 $\mathrm{dz}$ ，并由此导出 $\frac{\partial z}{\partial x}$ 与 $\frac{\partial z}{\partial y}$

解 令 $z = e^{u}\sin v, u = xy, v = x + y.$ 由于

$$
\mathrm{d} z = z _ {u} \mathrm{d} u + z _ {v} \mathrm{d} v = e ^ {u} \sin v \mathrm{d} u + e ^ {u} \cos v \mathrm{d} v,
$$

$$
\mathrm{d} u = y \mathrm{d} x + x \mathrm{d} y, \quad \mathrm{d} v = \mathrm{d} x + \mathrm{d} y,
$$

因此

$$
\begin{array}{l} \mathrm{d} z = e ^ {u} \sin v (y \mathrm{d} x + x \mathrm{d} y) + e ^ {u} \cos v (\mathrm{d} x + \mathrm{d} y) \\ = e ^ {x y} [ y \sin (x + y) + \cos (x + y) ] d x + e ^ {x y} [ x \sin (x + y) + \cos (x + y) ] d y, \\ \end{array}
$$

并由此得到

$$
\frac {\partial z}{\partial x} = e ^ {x y} \left[ y \sin (x + y) + \cos (x + y) \right],
$$

$$
\frac {\partial z}{\partial y} = e ^ {x y} \left[ x \sin (x + y) + \cos (x + y) \right],
$$

$$
\mathrm{d} z = e ^ {x y} \left[ y \sin (x + y) + \cos (x + y) \right] \mathrm{d} x + e ^ {x y} \left[ x \sin (x + y) + \cos (x + y) \right] \mathrm{d} y,
$$

# 复习思考题

1. 在一元函数章节里，利用对数求导法曾得到过一个结果：

$$
(x ^ {x}) ^ {\prime} = x ^ {x} (1 + \ln x) = x x ^ {x - 1} + x ^ {x} \ln x.
$$

不难看出等式右边两项恰好是把 $x^{x}$ 分别看成幂函数与指数函数求导数而得到的。

有人认为这是偶然的巧合，

也有人认为这是必然的结果。

试问哪一种看法是正确的？请说出依据。

# 复习思考题

2. 设由可微的 $u = u(x, y, t), x = x(s, t), y = y(s, t)$ 得到 $u = u(x(s, t), y(s, t), t)$ ，它是一个以 $s, t$ 为自变量的复合函数。考察下面计算复合函数偏导数的一种写法：

$$
{\frac {\partial u}{\partial t}} = {\frac {\partial u}{\partial x}} {\frac {\partial x}{\partial t}} + {\frac {\partial u}{\partial y}} {\frac {\partial y}{\partial t}} + {\frac {\partial u}{\partial t}},
$$

试问这个写法有何不妥？怎样纠正？

# 复习思考题

2. 设由可微的 $u = u(x, y, t), x = x(s, t), y = y(s, t)$ 得到 $u = u(x(s, t), y(s, t), t)$ ，它是一个以 $s, t$ 为自变量的复合函数。考察下面计算复合函数偏导数的一种写法：

$$
{\frac {\partial u}{\partial t}} = {\frac {\partial u}{\partial x}} {\frac {\partial x}{\partial t}} + {\frac {\partial u}{\partial y}} {\frac {\partial y}{\partial t}} + {\frac {\partial u}{\partial t}},
$$

试问这个写法有何不妥？怎样纠正？

$$
\begin{array}{l} \frac {\partial}{\partial t} u (x (s, t), y (s, t), t) \\ = u _ {x} (x (s, t), y (s, t), t)   x _ {t} (s, t) + u _ {y} (x (s, t), y (s, t), t)   y _ {t} (s, t) + u _ {t} (x (s, t), y (s, t), t). \\ \end{array}
$$

# 作业

P. 127

1 单、2

# 数学分析

2025-2026 (2)

Ch. 17C

# 沈超敏

# 计算机科学与技术学院

# 复习

![](images/e3a8838f36d1c2548fda8ee96e01465126bc8ad5efe236551e876793b3117932.jpg)

<details>
<summary>text_image</summary>

n
t
f'(x)
1
x
</details>

$$
\vec {n} = (- f ^ {\prime} (x), 1)
$$

$$
\vec {t} = (1, f ^ {\prime} (x))
$$

![](images/508848ed2390a14c01410846ff65a126b5b935b6b033a0c95e92b24554e495da.jpg)

<details>
<summary>text_image</summary>

n
t₂
t₁
r̂
</details>

$$
\vec {r}: (x, y) \rightarrow (x, y, f (x, y))
$$

$$
a \text { parametrigation }
$$

$$
\vec {t} _ {1} = \frac {\partial \vec {r}}{\partial x} = (1, 0, \partial_ {x} f)
$$

$$
\vec {t} _ {2} = \frac {\partial \vec {r}}{\partial y} = (0, 1, \partial y f)
$$

$$
\vec {n} = \vec {t} _ {1} \times \vec {t} _ {2} = (- \partial_ {x} f, - \partial_ {y} f, 1)
$$

# 第十七章 多元函数微分学

§3 方向导数与梯度

# 方向导数与梯度

# 定义 (1)

设函数 $f(x,y,z)$ 在点 $P_0(x_0,y_0,z_0)$ 的某邻域 $U(P_0)\subset \mathbb{R}^3$ 内有定义， $\vec{l}$ 为从点 $P_{0}$ 出发的射线．任给 $P(x,y,z)\in \vec{l}\cap U(P_0)$ ，记 $\rho = |P_0P|$ ，若极限

$$
\lim _ {\rho \to 0 ^ {+}} \frac {\Delta_ {\vec {l}} f}{\rho} = \lim _ {\rho \to 0 ^ {+}} \frac {f (P) - f \left(P _ {0}\right)}{\rho}
$$

存在, 则称此极限为函数 $f$ 在点 $P_0$ 沿方向 $\vec{l}$ 的方向导数, 记作 $\left.\frac{\partial f}{\partial\vec{l}}\right|_{P_0}, f_{\vec{l}}(P_0)$ 或 $f_{\vec{l}}(x_0, y_0, z_0)$ .

不难看出：若 $f$ 在点 $P_0$ 存在对 $x$ 的偏导数，则

1） $f$ 在点 $P_0$ 沿 $x$ 轴正方向的方向导数恰为

$$
f _ {\vec {l}} (P _ {0}) = f _ {x} \left(P _ {0}\right) \quad (\vec {l} = + \overrightarrow {O x})
$$

2）当 $\vec{l}$ 的方向为 x 轴的负方向时，则有

$$
f _ {\vec {l}} (P _ {0}) = - f _ {x} \left(P _ {0}\right) \quad (\vec {l} = - \overrightarrow {O x});
$$

对于 $f_{y}$ 与 $f_{z}$ 也有相应的结论.

定理 (17.6)

若 $f(x,y,z)$ 在点 $P_0(x_0,y_0,z_0)$ 可微，则 $f$ 在点 $P_0$ 沿任一方向 $\vec{l}$ 的方向导数都存在，且

$$
f _ {\vec {l}} (P _ {0}) = f _ {x} (P _ {0}) \cos \alpha + f _ {y} (P _ {0}) \cos \beta + f _ {z} (P _ {0}) \cos \gamma , \tag {1}
$$

其中 $\cos\alpha,\cos\beta,\cos\gamma$ 为 $\vec{l}$ 的方向余弦.

不难看出：若 $f$ 在点 $P_0$ 存在对 $x$ 的偏导数，则

1） $f$ 在点 $P_0$ 沿 $x$ 轴正方向的方向导数恰为

$$
f _ {\vec {l}} (P _ {0}) = f _ {x} \left(P _ {0}\right) \quad (\vec {l} = + \overrightarrow {O x})
$$

2）当 $\vec{l}$ 的方向为 x 轴的负方向时，则有

$$
f _ {\vec {l}} (P _ {0}) = - f _ {x} \left(P _ {0}\right) \quad (\vec {l} = - \overrightarrow {O x});
$$

对于 $f_{y}$ 与 $f_{z}$ 也有相应的结论.

定理 (17.6)

若 $f(x,y,z)$ 在点 $P_0(x_0,y_0,z_0)$ 可微，则 $f$ 在点 $P_0$ 沿任一方向 $\vec{l}$ 的方向导数都存在，且

$$
f _ {\vec {l}} (P _ {0}) = f _ {x} \left(P _ {0}\right) \cos \alpha + f _ {y} \left(P _ {0}\right) \cos \beta + f _ {z} \left(P _ {0}\right) \cos \gamma ,, \tag {1}
$$

其中 $\cos\alpha,\cos\beta,\cos\gamma$ 为 $\vec{l}$ 的方向余弦.

证设 $P(x,y,z)$ 为 $\vec{l}$ 上任一点，于是有

$$
\left. \begin{array}{l} \Delta x = x - x _ {0} = \rho \cos \alpha \\ \Delta y = y - y _ {0} = \rho \cos \beta \\ \Delta z = z - z _ {0} = \rho \cos \gamma . \end{array} \right\} \tag {2}
$$

![](images/c2ed13ebc5ce1cf7135bb40e8ba17ece24f616c10037da465230936fea402c6c.jpg)

<details>
<summary>text_image</summary>

z
Δ z
P
l
P₀
Δ x
Δ y
O
y
x
图17-5
</details>

由假设 $f$ 在点 $P_0$ 可微，则有

$$
f (P) - f \left(P _ {0}\right) = f _ {x} \left(P _ {0}\right) \Delta x + f _ {y} \left(P _ {0}\right) \Delta y + f _ {z} \left(P _ {0}\right) \Delta z + o (\rho).
$$

上式左、右两边皆除以 $\rho$ ，并根据（2）式可得

$$
\begin{array}{l} (f (P) - f \left(P _ {0}\right)) / \rho = f _ {x} \left(P _ {0}\right) \Delta x / \rho + f _ {y} \left(P _ {0}\right) \Delta y / \rho + f _ {z} \left(P _ {0}\right) \Delta z / \rho + o (\rho) / \rho \\ = f _ {x} \left(P _ {0}\right) \cos \alpha + f _ {y} \left(P _ {0}\right) \cos \beta + f _ {z} \left(P _ {0}\right) \cos \gamma + o (\rho) / \rho . \\ \end{array}
$$

因为 $\lim_{\rho\to0^{+}}o(\rho)/\rho=0,$ 所以上式左边的极限存在:

$$
\begin{array}{l} f _ {\vec {l}} (P _ {0}) = \lim _ {\rho \rightarrow 0 ^ {+}} (f (P) - f (P _ {0})) / \rho \\ = f _ {x} \left(P _ {0}\right) \cos \alpha + f _ {y} \left(P _ {0}\right) \cos \beta + f _ {z} \left(P _ {0}\right) \cos \gamma . \\ \end{array}
$$

对于二元函数 $f(x,y)$ 来说, 相应于 (1) 的结果为

$$
f _ {\vec {l}} \left(x _ {0}, y _ {0}\right) = f _ {x} \left(x _ {0}, y _ {0}\right) \cos \alpha + f _ {y} \left(x _ {0}, y _ {0}\right) \cos \beta , \tag {2}
$$

其中 $\alpha,\beta$ 是 $R^{2}$ 中向量 $\vec{l}$ 的方向角.

$$
\begin{array}{l} (f (P) - f \left(P _ {0}\right)) / \rho = f _ {x} \left(P _ {0}\right) \Delta x / \rho + f _ {y} \left(P _ {0}\right) \Delta y / \rho + f _ {z} \left(P _ {0}\right) \Delta z / \rho + o (\rho) / \rho \\ = f _ {x} \left(P _ {0}\right) \cos \alpha + f _ {y} \left(P _ {0}\right) \cos \beta + f _ {z} \left(P _ {0}\right) \cos \gamma + o (\rho) / \rho . \\ \end{array}
$$

因为 $\lim_{\rho\to0^{+}}o(\rho)/\rho=0,$ 所以上式左边的极限存在:

$$
\begin{array}{l} f _ {\vec {l}} (P _ {0}) = \lim _ {\rho \rightarrow 0 ^ {+}} (f (P) - f (P _ {0})) / \rho \\ = f _ {x} \left(P _ {0}\right) \cos \alpha + f _ {y} \left(P _ {0}\right) \cos \beta + f _ {z} \left(P _ {0}\right) \cos \gamma . \\ \end{array}
$$

对于二元函数 $f(x,y)$ 来说, 相应于 (1) 的结果为

$$
f _ {\vec {l}} (x _ {0}, y _ {0}) = f _ {x} \left(x _ {0}, y _ {0}\right) \cos \alpha + f _ {y} \left(x _ {0}, y _ {0}\right) \cos \beta , \tag {2}
$$

其中 $\alpha,\beta$ 是 $R^{2}$ 中向量 $\vec{l}$ 的方向角.

# 例 (1)

设 $f(x,y,z) = x + y^{2} + z^{3}$ , 求 $f$ 在点 $P_0(1,1,1)$ 处沿着指向点 $P_{1}(3, - 1,2)$ 的方向导数.

解 易见 f 在点 $P_{0}$ 可微. 故由

$$
f _ {x} \left(P _ {0}\right) = 1, f _ {y} \left(P _ {0}\right) = 2, f _ {z} \left(P _ {0}\right) = 3,
$$

以及 $\vec{l}=\overrightarrow{P_{0}P_{1}}=(2,-2,1)$ 的方向余弦

$$
\cos \alpha = \frac {\overrightarrow {p p _ {0}} \cdot \overrightarrow {i}}{| \overrightarrow {p p _ {0}} |} = \frac {2}{\sqrt {2 ^ {2} + (- 2) ^ {2} + 1 ^ {2}}} = \frac {2}{3},
$$

$$
\cos \beta = \frac {\overrightarrow {p p _ {0}} \cdot \overrightarrow {j}}{| \overrightarrow {p p _ {0}} |} = \frac {- 2}{3}, \quad \cos \gamma = \frac {\overrightarrow {p p _ {0}} \cdot \overrightarrow {k}}{| \overrightarrow {p p _ {0}} |} = \frac {1}{3},
$$

按公式 (1) 可求得

$$
f _ {\vec {l}} (P _ {0}) = 1 \cdot \frac {2}{3} + 2 \cdot \left(- \frac {2}{3}\right) + 3 \cdot \frac {1}{3} = \frac {1}{3}.
$$

# 例 (2)

函数

$$
f (x, y) = \left\{ \begin{array}{l l} 1, & \text {当} 0 <   y <   x ^ {2}, - \infty <   x <   + \infty \text {时}, \\ 0, & \text {其余部分}. \end{array} \right.
$$

已知它在原点不连续（当然也就不可微）。但在始于原点的任何射线上，都存在包含原点的充分小的一段，在这一段上 $f$ 的函数值恒为零。

于是由方向导数定义，在原点处沿任何方向 $\vec{l}$ 都有 $f_{\vec{l}}(0,0) = 0$

![](images/eb66cd797da3dc5f213194d59ad8fbebb571daa615514561c26a1af1535e24ca.jpg)

<details>
<summary>text_image</summary>

f(x,y) = 0
f(x,y) = 1
f(x,y) = 1
O
x
y
f(x,y) = 0
</details>

# 例题

4、 $u = x^{2} + y^{2}$ 在点 $M(1,1)$ 处沿 $\vec{l} = (1,1)$ 方向的方向导数是 \_\_\_\_。

$2\sqrt{2}$

# 例题

4、 $u = x^{2} + y^{2}$ 在点 $M(1,1)$ 处沿 $\vec{l} = (1,1)$ 方向的方向导数是 \_\_\_\_。

$$
2 \sqrt {2}
$$

# 说明

(i) 函数在一点可微 $\Longrightarrow$ 方向导数存在

(ii) 函数在一点连续同样不是方向导数存在的必要条件，当然也非充分条件（对此读者应能举出反例）