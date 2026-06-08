# 幂级数的运算

# 定理 (14.9)

若幂级数 $\sum_{n=0}^{\infty} a_n x^n$ 与 $\sum_{n=0}^{\infty} b_n x^n$ 在 $x = 0$ 的某邻域内有相同的和函数, 则它们同次幂项的系数相等, 即

$$
a _ {n} = b _ {n} \quad (n = 1, 2, \dots).
$$

这个定理的结论可直接由定理 14.8 的推论 2 得到.

根据这个推论还可推得: 若幂级数 (2) 的和函数为奇 (偶) 函数, 则 (2) 式不出现偶 (奇) 次幂的项.

# 定理 (14.10)

若 $\sum_{n=0}^{\infty} a_n x^n$ 与 $\sum_{n=0}^{\infty} b_n x^n$ 的收敛半径分别为 $R_a$ 和 $R_b$ , 则

$$
\lambda \sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n} = \sum_ {n = 0} ^ {\infty} \lambda a _ {n} x ^ {n}, \quad | x | <   R _ {a},
$$

$$
\sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n} \pm \sum_ {n = 0} ^ {\infty} b _ {n} x ^ {n} = \sum_ {n = 0} ^ {\infty} \left(a _ {n} \pm b _ {n}\right) x ^ {n}, | x | <   R,
$$

$$
\left(\sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n}\right) \left(\sum_ {n = 0} ^ {\infty} b _ {n} x ^ {n}\right) = \sum_ {n = 0} ^ {\infty} c _ {n} x ^ {n}, | x | <   R,
$$

式中 $\lambda$ 为常数, $R = \min\left\{R_{a}, R_{b}\right\}$ , $c_{n} = \sum_{k=0}^{n} a_{k} b_{n-k}$ .

定理的证明可由数项级数的相应性质推出.

例 (6)

几何级数在收敛域 $(-1,1)$ 内有

$$
f (x) = \boxed {\frac {1}{1 - x} = 1 + x + x ^ {2} + \dots + x ^ {n} + \dots} \tag {10}
$$

对级数（10）在 $(-1,1)$ 内逐项求导得

$$
f ^ {\prime} (x) = \boxed {\frac {1}{(1 - x) ^ {2}} = 1 + 2 x + 3 x ^ {2} + \dots + n x ^ {n - 1} + \dots}, \tag {11}
$$

$$
f ^ {\prime \prime} (x) = \frac {2 !}{(1 - x) ^ {3}} = 2 + 3 \cdot 2 x + \dots + n (n - 1) x ^ {n - 2} + \dots , \tag {12}
$$

将级数（10）在 $[0, x]$ (x < 1) 上逐项求积得到

$$
\int_ {0} ^ {x} \frac {\mathbf {d} t}{1 - t} = \sum_ {n = 0} ^ {\infty} \int_ {0} ^ {x} t ^ {n} \mathbf {d} t
$$

所以

$$
\boxed {\ln \frac {1}{1 - x} = x + \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} \dots + \frac {x ^ {n + 1}}{n + 1} + \dots} \quad (| x | <   1).
$$

所以

$$
\ln \frac {1}{1 - x} = x + \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} \dots + \frac {x ^ {n + 1}}{n + 1} + \dots \quad (| x | <   1).
$$

上式对 $x = -1$ 也成立 (参见本节习题3). 于是有

$$
\ln {\frac {1}{2}} = - 1 + \frac {1}{2} - \frac {1}{3} \dots + \frac {(- 1) ^ {n}}{n} + \dots ,
$$

$$
\boxed {\ln 2 = 1 - \frac {1}{2} + \frac {1}{3} \dots + \frac {(- 1) ^ {n - 1}}{n} + \dots .}
$$

从这个例子可以看到: 由已知级数 (10) 的和函数, 通过逐项求导或逐项求积, 可间接地求得级数 (11)、(12) 或 (13) 的和函数.

求 $s(x)$ , 而 $s'(x)$ 可写成某个容易求的幂级数 $\sum g(x) = h(x)$ , 求出后 $s(x) = \int h(x) dx + C$ , 再决定 $C$

例

求 $s(x) = x - \frac{x^2}{2} +\frac{x^3}{3} -\frac{x^4}{4} +\dots \frac{(-1)^{n + 1}}{n} x^n +\dots$

事实上，由 Taylor， $s(x)=\ln(1+x)$ ，假设不知道这件事

$$
s ^ {\prime} (x) = 1 - x + x ^ {2} - x ^ {3} + \dots = \frac {1}{1 + x}, \therefore
$$

$$
s (x) = \int {\frac {1}{1 + x}} d x = \ln (1 + x) + C
$$

令 x = 0, 得 c = 0.

$$
s (x) = \ln (1 + x)
$$

求 $s(x)$ , 而 $\int s(x)dx$ 可写成某个容易求的幂级数 $\sum g(x) = h(x)$ , 求出后 $s(x) = h'(x)$

例

$$
s (x) = 1 + 2 x + 3 x ^ {2} + \dots + n x ^ {n - 1} + \dots
$$

$$
\int s (x) d x = 1 + x + x ^ {2} + \dots = \frac {1}{1 - x}
$$

$$
s (x) = \frac {1}{(1 - x) ^ {2}}
$$

# 求 $s(x)$ , 而 $s'(x)$ 或 $\int s(x)dx$ 可写成包含某个容易求的幂级数 $\sum g(x) = h(x)$ 的乘积, 算出乘积, 然后逆运算

仍然

例

$$
s (x) = 1 + 2 x + 3 x ^ {2} + \dots + n x ^ {n - 1} + \dots
$$

$$
\int s (x) d x = x + x ^ {2} + \dots = x \frac {1}{1 - x}
$$

$$
s (x) = (\frac {x}{1 - x}) ^ {\prime} = (\frac {x - 1}{1 - x} + \frac {1}{1 - x}) ^ {\prime}
$$

仍然得到和前面相同的答案。

# 例 (7)

求幂级数 $\sum_{n=1}^{\infty}(-1)^{n-1}n^{2}x^{n}$ 的和函数.

解 首先求出收敛域. 因为 $\lim_{x\to \infty}\sqrt[n]{n^2} = 1$ ，且级数 $\sum_{n=1}^{\infty} n^2$ 与 $\sum_{n=1}^{\infty} (-1)^{n-1} n^2$ 都发散，所以收敛域为 $(-1, 1)$ .

设 $S(x) = \sum_{n=1}^{\infty} (-1)^{n-1} n^2 x^n = x \sum_{n=1}^{\infty} (-1)^{n-1} n^2 x^{n-1} = x \cdot g(x) \quad x \in (-1, 1)$ .

因为

$$
\begin{array}{l} \int_ {0} ^ {x} g (t) \mathrm{d} t = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n ^ {2} \int_ {0} ^ {x} t ^ {n - 1} \mathrm{d} t \\ = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n x ^ {n} = x \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n x ^ {n - 1} = x h (x). \\ \end{array}
$$

# 例 (7)

求幂级数 $\sum_{n=1}^{\infty}(-1)^{n-1}n^{2}x^{n}$ 的和函数.

解 首先求出收敛域. 因为 $\lim_{x\to \infty}\sqrt[n]{n^2} = 1$ ，且级数 $\sum_{n=1}^{\infty} n^2$ 与 $\sum_{n=1}^{\infty} (-1)^{n-1} n^2$ 都发散，所以收敛域为 $(-1, 1)$ .

设 $S(x) = \sum_{n=1}^{\infty} (-1)^{n-1} n^2 x^n = x \sum_{n=1}^{\infty} (-1)^{n-1} n^2 x^{n-1} = x \cdot g(x) \quad x \in (-1, 1)$ .

因为

$$
\begin{array}{l} \int_ {0} ^ {x} g (t) \mathrm{d} t = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n ^ {2} \int_ {0} ^ {x} t ^ {n - 1} \mathrm{d} t \\ = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n x ^ {n} = x \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n x ^ {n - 1} = x h (x). \\ \end{array}
$$

对 $h(x)$ 逐项积分, 得

$$
\begin{array}{l} \int_ {0} ^ {x} h (t) \mathrm{d} t = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n \int_ {0} ^ {x} t ^ {n - 1} \mathrm{d} t = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} x ^ {n} \\ = \frac {x}{1 + x}, \quad x \in (- 1, 1). \\ \end{array}
$$

所以 $h(x)=\left(\frac{x}{1+x}\right)^{\prime}=\frac{1}{(1+x)^{2}};$

$$
g (x) = (x h (x)) ^ {\prime} = \left[ \frac {x}{(1 + x) ^ {2}} \right] ^ {\prime} = \frac {1 - x}{(1 + x) ^ {3}};
$$

于是 $S(x)=xg(x)=\frac{x-x^{2}}{(1+x)^{3}}\quad x\in(-1,1)$ .

本题还可以用逐项求导的方法, 请自行练习.

1. \*\* 从几何级数开始：\*\*

$$
\sum_ {n = 0} ^ {\infty} z ^ {n} = \frac {1}{1 - z}. | z | <   1
$$

2. 对上述级数关于 z 求导，由于在收敛域内可以逐项求导，得到

$$
{\frac {d}{d z}} \left(\sum_ {n = 0} ^ {\infty} z ^ {n}\right) = \sum_ {n = 1} ^ {\infty} n z ^ {n - 1} = {\frac {d}{d z}} \left({\frac {1}{1 - z}}\right) = {\frac {1}{(1 - z) ^ {2}}}.
$$

两边乘以 z 得

$$
\sum_ {n = 1} ^ {\infty} n z ^ {n} = \frac {z}{(1 - z) ^ {2}}.
$$

3. 令

$$
S (z) = \sum_ {n = 1} ^ {\infty} n z ^ {n} = \frac {z}{(1 - z) ^ {2}},
$$

对 $S(z)$ 再次关于 z 求导:

$$
S ^ {\prime} (z) = \sum_ {n = 1} ^ {\infty} n ^ {2} z ^ {n - 1} = \frac {d}{d z} \left(\frac {z}{(1 - z) ^ {2}}\right).
$$

用乘积求导法则计算右侧的导数：

$$
\frac {d}{d z} \left(\frac {z}{(1 - z) ^ {2}}\right) = \frac {(1 - z) ^ {2} - z \cdot 2 (1 - z) (- 1)}{(1 - z) ^ {4}} = \frac {(1 - z) ^ {2} + 2 z (1 - z)}{(1 - z) ^ {4}}.
$$

将分子整理：

$$
(1 - z) ^ {2} + 2 z (1 - z) = (1 - z) \big [ (1 - z) + 2 z \big ] = (1 - z) (1 + z).
$$

因此，

$$
S ^ {\prime} (z) = \frac {(1 - z) (1 + z)}{(1 - z) ^ {4}} = \frac {1 + z}{(1 - z) ^ {3}}.
$$

最后，将两边乘以 z 得：

$$
\sum_ {n = 1} ^ {\infty} n ^ {2} z ^ {n} = z S ^ {\prime} (z) = \frac {z (1 + z)}{(1 - z) ^ {3}}.
$$

这样，我们就导出了

$$
\sum_ {n = 1} ^ {\infty} n ^ {2} z ^ {n} = \frac {z (1 + z)}{(1 - z) ^ {3}} \quad (| z | <   1).
$$

接下来，我们考虑

$$
\sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n ^ {2} x ^ {n}.
$$

令 $z = -x$ ，代入上式得到

$$
\sum_ {n = 1} ^ {\infty} n ^ {2} (- x) ^ {n} = \frac {- x (1 - x)}{(1 + x) ^ {3}}.
$$

注意到

$$
(- 1) ^ {n - 1} = - (- 1) ^ {n},
$$

所以原级数可以写成

$$
\sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n ^ {2} x ^ {n} = - \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} n ^ {2} x ^ {n} = - \sum_ {n = 1} ^ {\infty} n ^ {2} (- x) ^ {n}.
$$

因此，

$$
\sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n ^ {2} x ^ {n} = - \left(\frac {- x (1 - x)}{(1 + x) ^ {3}}\right) = \frac {x (1 - x)}{(1 + x) ^ {3}}.
$$

# 本节总结

# 定理 (14.1 阿贝尔定理)

若 (2) 在 $x = \bar{x} \neq 0$ 收敛, 则对满足 $|x| < |\bar{x}|$ 的任何 $x$ , 幂级数 (2) 收敛而且绝对收敛; $x = \bar{x}$ 时发散, 则对满足 $|x| > |\bar{x}|$ 的任何 $x$ , 幂级数 (2) 发散.

# 定理 (14.4)

若幂级数 (2) 的收敛半径为 $R > 0$ ，则在它的收敛区间 $(-R, R)$ 内任一闭区间 $[a, b] \subset (-R, R)$ 上，级数 (2) 都一致收敛 (绝对收敛).

# 定理 (14.5)

若幂级数 (2) 的收敛半径为 $R > 0$ , 且在 $x = R$ (或 $x = -R$ ) 时收敛, 则级数 (2) 在 $[0, R]$ (或 $[-R, 0]$ ) 上一致收敛 (没说绝对收敛).

计算总结: (几乎) 所有的计算, 都从 $1 + x + x^{2} + \cdots = \frac{1}{1 - x} \left( |x| < 1 \right)$ 衍生出来

# 复习思考题

1. 幂级数 $\sum_{n=0}^{\infty}a_{n}x^{n},\quad\sum_{n=0}^{\infty}na_{n}x^{n-1},\quad\sum_{n=0}^{\infty}\frac{a_{n}}{n+1}x^{n+1}$ 有相同收敛半径，试问它们的收敛域之间有什么关系？  
2. 一个幂级数有无限多个项的系数为零, 称为缺项幂级数. 例 4 给出了求缺项幂级数收敛半径的方法, 除此以外还有其他方法吗? 请读者总结.  
3. 逐项求导和逐项求积是求幂级数和函数的一个有效的方法，请总结出求和函数的常规方法.

作业 P. 55, 1 单, 2 单

# 数学分析

2025-2026 (2)

Ch. 14b

# 沈超敏

# 计算机科学与技术学院

# 作业:P. 55

3. 证明：设 $f(x) = \sum_{n=0}^{\infty} a_n x^n$ 在 $|x| < R$ 内收敛，若 $\sum_{n=0}^{\infty} \frac{a_n}{n+1} R^{n+1}$ 也收敛，则

$$
\int_ {0} ^ {R} f (x) \mathrm{d} x = \sum_ {n = 0} ^ {\infty} \frac {a _ {n}}{n + 1} R ^ {n + 1}
$$

(注意:这里不管 $\sum_{n=0}^{\infty}a_{n}x^{n}$ 在x=R是否收敛).应用这个结果证明：

$$
\int_ {0} ^ {1} \frac {1}{1 + x} \mathrm{d} x = \ln 2 = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \frac {1}{n}.
$$

# 证明思路

# 1. 已知条件

- 设幂级数 $f(x) = \sum_{n=0}^{\infty} a_n x^n$ 在 $|x| < R$ 内收敛。  
- 若级数 $\sum_{n=0}^{\infty} \frac{a_n}{n+1} R^{n+1}$ 也收敛。

# 2. 逐项积分

\- 在 $|x| < R$ 内，幂级数按项积分：

$$
\int_ {0} ^ {R} f (x) d x = \left. \int_ {0} ^ {R} \sum_ {n = 0} ^ {\infty} a _ {n} x ^ {n} d x \right.
$$

若积分与求和号可以交换顺序，则：

$$
\sum_ {n = 0} ^ {\infty} \int_ {0} ^ {P} a _ {n} x ^ {n}   d x
$$

\- 计算单个项的积分：

$$
\int_ {0} ^ {R} a _ {n} x ^ {n} d x = a _ {n} \int_ {0} ^ {R} x ^ {n} d x = a _ {n} \frac {R ^ {n + 1}}{n + 1}
$$

\- 所以:

$$
\int_ {0} ^ {R} f (x) d x = \sum_ {n = 0} ^ {\infty} \frac {a _ {n}}{n + 1} R ^ {n + 1}
$$

# 3. 换序的正当性

\- 由于假设 $\sum_{n=0}^{\infty} \frac{a_n}{n+1} R^{n+1}$ 也收敛，因此逐项积分是合法的（根据Weierstrass逐项积分定理）。

# 定理内容

设函数级数：

$$
\sum_ {n = 0} ^ {\infty} f _ {n} (x)
$$

在区间 $[a,b]$ 上逐项收敛，即存在一个极限函数：

$$
S (x) = \sum_ {n = 0} ^ {\infty} f _ {n} (x),
$$

如果满足以下条件：

1. 级数一致收敛 (uniform convergence) 于 $S(x)$ 在区间 $[a, b]$ 上;  
2. 每一项 $f_{n}(x)$ 在 $[a, b]$ 上都可积;

则可以将求和与积分交换：

$$
\int_ {a} ^ {b} S (x) d x = \sum_ {n = 0} ^ {\infty} \int_ {a} ^ {b} f _ {n} (x) d x.
$$

即：

$$
\int_ {a} ^ {b} \sum_ {n = 0} ^ {\infty} f _ {n} (x) d x = \sum_ {n = 0} ^ {\infty} \int_ {a} ^ {b} f _ {n} (x) d x.
$$

# 上节课内容回顾

https://www.geogebra.org/m/rfdkjwpx

# §14.2 函数的幂级数展开

由泰勒公式知道, 可以将满足一定条件的函数表示为一个多项式与一个余项的和.

如果能将一个满足适当条件的函数在某个区间上表示成一个幂级数, 就为函数的研究提供了一种新的方法.

1 泰勒级数  
② 初等函数的幂级数展开式（直接、间接）  
③ 某些非初等函数的幂级数展开式

# 泰勒级数

第六章 §3 的泰勒定理中曾指出, 若函数 $f$ 在点 $x_0$ 的某邻域内存在直至 $n + 1$ 阶的连续导数, 则

$$
f (x) = f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} \left(x - x _ {0}\right) ^ {n} + R _ {n} (x), \tag {1}
$$

这里为 $R_{n}(x)$ 拉格朗日型余项

$$
R _ {n} (x) = \frac {f ^ {(n + 1)} (\xi)}{(n + 1) !} (x - x _ {0}) ^ {n + 1}, \tag {2}
$$

其中 $\xi$ 在 x 与 $x_{0}$ 之间, 称 (1) 式为 f 在点 $x_{0}$ 的泰勒公式.

由于余项 $R_{n}(x)$ 是关于 $(x - x_0)^{n}$ 的高阶无穷小，因此在点 $x_0$ 附近 $f$ 可用(1)式右边的多项式来近似代替，这是泰勒公式带来的重要结论.

再进一步, 设函数 $f$ 在 $x = x_0$ 处存在任意阶导数, 就可以由函数 $f$ 得到一个幂级数

$$
f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} \left(x - x _ {0}\right) ^ {n} + \dots , \tag {3}
$$

通常称 (3) 式为 f 在 $x = x_{0}$ 处的泰勒级数.

级数 (3) 是否能在 $x_0$ 附近确切地表达 $f$ , 或者说 (3) 在 $x_0$ 附近的和函数是否就是 $f$ 本身?

例 (1)

$$
f (x) = \left\{ \begin{array}{l l} \mathrm{e} ^ {- \frac {1}{x ^ {2}}}, & x \neq 0, \\ 0, & x = 0 \end{array} \right.
$$

![](images/71e4b539d74ce3a6773ca5f47c2d5fa9fbd1caab87a0c99232d215a81467b030.jpg)

<details>
<summary>line</summary>

| x | y |
|---|---|
| -5 | 1 |
| -4 | 1 |
| -3 | 1 |
| -2 | 0.87 |
| -1 | 0.46 |
| 0 | 0 |
| 1 | 0.87 |
| 2 | 1 |
| 3 | 1 |
| 4 | 1 |
</details>

在 x = 0 处的任意阶导数都等于 0 ( $\S6.4$ 第二段末尾), 即 $f^{(n)}(0) = 0, n = 1, 2, \cdots$ , 因此 f 在 x = 0 的泰勒级数为

$$
0 + 0 \cdot x + \frac {0}{2 !} x ^ {2} + \dots + \frac {0}{n !} x ^ {n} + \dots
$$

显然它在 $(- \infty, + \infty)$ 上收敛，且其和函数 $S(x) = 0$ 。由此看到，对一切 $x \neq 0$ 都有 $f(x) \neq S(x)$ 。

上例说明, 具有任意阶导数的函数, 泰勒级数并不都能收敛于该函数本身, 哪怕在很小的一个邻域内.

# $e^{-\frac{1}{x^2}} (x \neq 0)$ 的导数

$$
f (x) = e ^ {- \frac {1}{x ^ {2}}} \quad (x \neq 0)
$$

它的任意阶导数都可以写成：

$$
f ^ {(n)} (x) = P _ {n} \left(\frac {1}{x}\right) e ^ {- \frac {1}{x ^ {2}}}
$$

其中 $P_{n}$ 是一个关于 $\frac{1}{x}$ 的多项式（次数 3n）。

# 一、先看前几阶（建立直觉）

我们直接算几阶：

1 一阶导

$$
f ^ {\prime} (x) = e ^ {- 1 / x ^ {2}} \cdot \frac {2}{x ^ {3}}
$$

2 二阶导

$$
f ^ {\prime \prime} (x) = e ^ {- 1 / x ^ {2}} \left(\frac {4}{x ^ {6}} - \frac {6}{x ^ {4}}\right)
$$

3 三阶导（略写结构）

$$
f ^ {(3)} (x) = e ^ {- 1 / x ^ {2}} \left(\frac {8}{x ^ {9}} - \frac {3 6}{x ^ {7}} + \frac {2 4}{x ^ {5}}\right)
$$

# 极限分析

\- 当 $x > 0$ 时：

$$
\left| \frac {e ^ {- \frac {1}{x ^ {2}}}}{x} \right|
$$

由于指数函数 $e^{-\frac{1}{x^2}}$ 下降得比任何幂函数快，因此对于任意正数 $M$ ，都存在足够小的 $x$ ，使得：

$$
e ^ {- \frac {1}{x ^ {2}}} <   x M.
$$

于是

$$
\frac {e ^ {- \frac {1}{x ^ {2}}}}{x} <   M.
$$

令 $M\to 0$ ，可得：

$$
\lim _ {x \rightarrow 0 ^ {+}} \frac {e ^ {- \frac {1}{x ^ {2}}}}{x} = 0.
$$

\- 当 $x < 0$ 时，类似分析：

$$
\lim _ {x \rightarrow 0 ^ {-}} \frac {e ^ {- \frac {1}{x ^ {2}}}}{x} = 0.
$$

那么怎样的函数, 其泰勒级数才能收敛于它本身呢?

# 定理 (14.11)

设 f 在点 $x_{0}$ 具有任意阶导数,

f 在区间 $(x_{0}-r, x_{0}+r)$ 上等于它的泰勒级数的和函数 $\Longleftrightarrow$

对一切满足不等式 $|x - x_0| < r$ 的 $x$ , 有 $\lim_{n \to \infty} R_n(x) = 0$ , 这里 $R_n(x)$ 是 $f$ 在点 $x_0$ 泰勒公式的余项.

如果 $f$ 能在点 $x_0$ 的某邻域上等于其泰勒级数的和函数，则称函数 $f$ 在点 $x_0$ 的这一邻域内可展开成泰勒级数，并称等式

$$
f (x) = f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} \left(x - x _ {0}\right) ^ {n} + \dots
$$

的右边为 f 在 $x = x_{0}$ 处的泰勒展开式, 或幂级数展开式.

由级数的逐项求导性质可得: 若 $f$ 为幂级数 $\sum_{n=0}^{\infty} a_n x^n$ 在收敛区间 $(-R, R)$ 上的和函数, 则 $\sum_{n=0}^{\infty} a_n x^n$ 就是 $f$ 在 $(-R, R)$ 上的泰勒展开式, 即幂级数展开式是惟一的.

在实际应用上, 主要讨论函数在 $x_{0}=0$ 处的展开式:

$$
f (0) + \frac {f ^ {\prime} (0)}{1 !} x + \frac {f ^ {\prime \prime} (0)}{2 !} x ^ {2} + \dots + \frac {f ^ {(n)} (0)}{n !} x ^ {n} + \dots ,
$$

称为麦克劳林级数.

如果 $f$ 能在点 $x_0$ 的某邻域上等于其泰勒级数的和函数，则称函数 $f$ 在点 $x_0$ 的这一邻域内可展开成泰勒级数，并称等式

$$
f (x) = f \left(x _ {0}\right) + f ^ {\prime} \left(x _ {0}\right) \left(x - x _ {0}\right) + \frac {f ^ {\prime \prime} \left(x _ {0}\right)}{2 !} \left(x - x _ {0}\right) ^ {2} + \dots + \frac {f ^ {(n)} \left(x _ {0}\right)}{n !} \left(x - x _ {0}\right) ^ {n} + \dots
$$

的右边为 f 在 $x = x_{0}$ 处的泰勒展开式, 或幂级数展开式.

由级数的逐项求导性质可得: 若 $f$ 为幂级数 $\sum_{n=0}^{\infty} a_n x^n$ 在收敛区间 $(-R, R)$ 上的和函数, 则 $\sum_{n=0}^{\infty} a_n x^n$ 就是 $f$ 在 $(-R, R)$ 上的泰勒展开式, 即幂级数展开式是惟一的.

在实际应用上, 主要讨论函数在 $x_{0}=0$ 处的展开式:

$$
f (0) + \frac {f ^ {\prime} (0)}{1 !} x + \frac {f ^ {\prime \prime} (0)}{2 !} x ^ {2} + \dots + \frac {f ^ {(n)} (0)}{n !} x ^ {n} + \dots ,
$$

称为麦克劳林级数.

从定理 14.11 知道, 余项对确定函数能否展开为幂级数是极为重要的

当 $x_{0}=0$ 时的三种余项.

积分型 $R_{n}(x)=\frac{1}{n!}\int_{0}^{x}f^{(n+1)}(t)(x-t)^{n}\mathrm{d}t,$

拉格朗日型 $R_{n}(x)=\frac{1}{(n+1)!}f^{(n+1)}(\xi)x^{n+1},\xi$ 在0与x之间,

柯西型 $R_{n}(x) = \frac{1}{n!} f^{(n + 1)}(\theta x)(1 - \theta)^{n}x^{n + 1},0\leq \theta \leq 1.$

# Lagrange 形式的构造

$$
\boxed {\phi (t) = f (t) - T _ {n} (t) - A (t - x _ {0}) ^ {n + 1}}
$$

# 再看：

√ 代入 $t = x_{0}$

$$
\phi (x _ {0}) = 0
$$

(自动成立)

√ 两选 A，使：

$$
\phi (x) = 0
$$

第1次 Rolle

$$
\phi (a) = \phi (x) = 0
$$

得:

$$
\exists \xi_ {1}, \quad \phi^ {\prime} (\xi_ {1}) = 0
$$

第2次 Rolle

利用：

$$
\phi^ {\prime} (a) = 0, \quad \phi^ {\prime} (\xi_ {1}) = 0
$$

得:

$$
\exists \xi_ {2}, \quad \phi^ {\prime \prime} (\xi_ {2}) = 0
$$

◆ ....

重复下去

第 $n+1$ 次

最终得到:

$$
\boxed {\exists \xi , \quad \phi^ {(n + 1)} (\xi) = 0}
$$

# 初等函数的幂级数展开式

例 (2)

求下面 k 次多项式函数的幂级数展开式.

$$
f (x) = c _ {0} + c _ {1} x + c _ {2} x ^ {2} + \dots + c _ {k} x ^ {k}
$$

解 由于

$$
f ^ {(n)} (0) = \left\{ \begin{array}{c l} n! c _ {n}, & n \leq k, \\ 0, & n > k, \end{array} \right.
$$

总有 $\lim_{n\to \infty}R_n(x) = 0$ ，因而

$$
\begin{array}{l} f (x) = f (0) + f ^ {\prime} (0) x + \frac {f ^ {\prime \prime} (0)}{2 !} x ^ {2} + \dots + \frac {f ^ {(k)} (0)}{k !} x ^ {k} \\ = c _ {0} + c _ {1} x + c _ {2} x ^ {2} + \dots + c _ {k} x ^ {k}, \\ \end{array}
$$

即多项式函数的幂级数展开式就是它本身.

# 例 (3)

求函数 $f(x)=\mathrm{e}^{x}$ 的幂级数展开式.

![](images/a320cf5722fd68e395dc85190be5540c95089c0c2747a673fc1228efd47c98a4.jpg)

<details>
<summary>line</summary>

| x    | y = e^x (n=0) | y = e^x (n=2) | y = e^x (n=3) |
| ---- | ------------- | ------------- | ------------- |
| -1   | 0             | 0             | 0             |
| 0    | 0             | 0             | 0             |
| 1    | 0             | 4             | 2             |
| 2    | 0             | 6             | 8             |
</details>

解 由于 $f^{(n)}(x)=\mathrm{e}^{x}, f^{(n)}(0)=1 (n=1,2,\cdots)$ ，因此 f 的拉格朗日余项为

$$
R _ {n} (x) = \frac {\mathrm{e} ^ {\theta x}}{(n + 1) !} x ^ {n + 1} \quad (0 \leq \theta \leq 1).
$$

显见 $|R_n(x)| \leq \frac{\mathrm{e}^{|x|}}{(n + 1)!}|x|^{n + 1}$ . 于是对任何实数 $x$ , 都有

$$
\lim _ {n \to \infty} \frac {\mathrm{e} ^ {| x |}}{(n + 1) !} | x | ^ {n + 1} = 0,
$$

因而 $\lim_{n\to\infty}R_{n}(x)=0.$

由定理 14.11 得到

$$
\mathrm{e} ^ {x} = 1 + \frac {1}{1 !} x + \frac {1}{2 !} x ^ {2} + \dots + \frac {1}{n !} x ^ {n} + \dots , x \in (- \infty , + \infty)
$$

# 例 (4)

正弦函数 $f(x) = \sin x$

$$
f ^ {(n)} (x) = \sin \left(x + \frac {n \pi}{2}\right) \quad n = 1, 2, \dots
$$

现在考察 f 的拉格朗日型余项 $R_{n}(x)$ . 因为 $n \to \infty$ 时,

$$
| R _ {n} (x) | = \left| \frac {\sin (\xi + (n + 1) \frac {\pi}{2})}{(n + 1) !} x ^ {n + 1} \right| \leq \frac {| x | ^ {n + 1}}{(n + 1) !} \rightarrow 0
$$

所以 $f(x)=\sin x$ 在 $(-∞,+∞)$ 上可以展开为麦克劳林级数:

$$
\sin x = x - \frac {x ^ {3}}{3 !} + \frac {x ^ {5}}{5 !} + \dots + (- 1) ^ {n + 1} \frac {x ^ {2 n - 1}}{(2 n - 1) !} + \dots
$$

![](images/dc45e35c6de6db5b2f76ac7ddfcc3b9cdfbc2f32c733761aa05f31df86ae44d9.jpg)

<details>
<summary>line</summary>

| x    | n = 1 | n = 2 | n = 3 | n = 4 | n = 5 |
| ---- | ----- | ----- | ----- | ----- | ----- |
| 0    | 0     | 0     | 0     | 0     | 0     |
| 1    | ~0.8  | ~0.9  | ~0.95 | ~0.9  | ~0.95 |
| 2    | ~0.9  | ~0.7  | ~0.8  | ~0.7  | ~0.8  |
| 3    | ~0.7  | ~-0.5 | ~0.5  | ~-0.3 | ~0.4  |
| 4    | ~0.3  | ~-1.0 | ~0.2  | ~-0.7 | ~0.1  |
| 5    | ~0.0  | ~-0.8 | ~0.0  | ~-0.9 | ~0.3  |
| 6    | ~-0.2 | ~-0.5 | ~-0.2 | ~-0.8 | ~0.6  |
</details>

同样可证 (或用逐项求导), 在 $(-∞,+∞)$ 上有

$$
\cos x = 1 - \frac {x ^ {2}}{2 !} + \frac {x ^ {4}}{4 !} + \dots + (- 1) ^ {n} \frac {x ^ {2 n}}{(2 n) !} + \dots
$$

# 例 (5)

函数 $f(x)=\ln(1+x)$

$$
f ^ {(n)} (x) = (- 1) ^ {n - 1} \frac {(n - 1) !}{(1 + x) ^ {n}},
$$

$$
f ^ {(n)} (0) = (- 1) ^ {n - 1} (n - 1)!,
$$

所以 $\ln (1 + x)$ 的麦克劳林级数是

$$
x - \frac {x ^ {2}}{2} + \frac {x ^ {3}}{3} - \frac {x ^ {4}}{4} + \dots + (- 1) ^ {n - 1} \frac {x ^ {n}}{n} + \dots . \tag {5}
$$

1）用比式判别法容易求得级数(5)的收敛半径 $R = 1$ ，且当 $x = 1$ 时收敛， $x = -1$ 时发散，故级数(5)的收敛域是 $(-1,1]$

2）下面讨论在 $(-1,1]$ 上它的余项的极限.

当 $0 \leq x \leq 1$ 时, 对拉格朗日型余项, 有

$$
\begin{array}{l} | R _ {n} (x) | = \left| \frac {(- 1) ^ {n}}{(n + 1) !} \frac {n !}{(1 + \xi) ^ {n + 1}} x ^ {n + 1} \right| = \frac {1}{(n + 1)} \left(\frac {x}{1 + \xi}\right) ^ {n + 1} \\ \leq \frac {1}{n + 1} \rightarrow 0 (n \rightarrow \infty) \\ \end{array}
$$

当 -1 < x < 0 时, 因拉格朗日型余项不易估计, 故改用柯西型余项

$$
R _ {n} (x) = \frac {1}{n !} f ^ {(n + 1)} (\theta x) (1 - \theta) ^ {n} x ^ {n + 1}, 0 \leq \theta \leq 1
$$

此时有

$$
\begin{array}{l} \left| R _ {n} (x) \right| = \left| \frac {1}{n !} (- 1) ^ {n} \frac {n !}{(1 + \theta x) ^ {n + 1}} (1 - \theta) ^ {n} x ^ {n + 1} \right| \\ = \frac {1}{1 + \theta x} \left(\frac {1 - \theta}{1 + \theta x}\right) ^ {n} | x | ^ {n + 1}, 0 \leq \theta \leq 1. \\ \end{array}
$$

因 $-1 < x < 0$ , 故 $1 - \theta \leq 1 + \theta x$ , 即 $0 \leq \frac{1 - \theta}{1 + \theta x} \leq 1$ . 所以 $|R_n(x)| \leq \frac{|x|^{n+1}}{1 - |x|} \to 0 (n \to \infty)$ . 这就证得在 $(-1, 1]$ 上 $\ln(1 + x)$ 的幂级数展开式就是 (5).

将 (5) 中 $x$ 换成 $x - 1$ , 就得到函数 $f(x) = \ln x$ 在 $x = 1$ 处的泰勒展开式:

$$
\ln x = (x - 1) - \frac {(x - 1) ^ {2}}{2} + \dots + (- 1) ^ {n - 1} \frac {(x - 1) ^ {n}}{n} + \dots ,
$$

其收敛域为 $(0,2]$ .

当 $0 \leq x \leq 1$ 时, 对拉格朗日型余项, 有

$$
\begin{array}{l} | R _ {n} (x) | = \left| \frac {(- 1) ^ {n}}{(n + 1) !} \frac {n !}{(1 + \xi) ^ {n + 1}} x ^ {n + 1} \right| = \frac {1}{(n + 1)} \left(\frac {x}{1 + \xi}\right) ^ {n + 1} \\ \leq \frac {1}{n + 1} \rightarrow 0 (n \rightarrow \infty) \\ \end{array}
$$

当 -1 < x < 0 时, 因拉格朗日型余项不易估计, 故改用柯西型余项

$$
R _ {n} (x) = \frac {1}{n !} f ^ {(n + 1)} (\theta x) (1 - \theta) ^ {n} x ^ {n + 1}, 0 \leq \theta \leq 1
$$

此时有

$$
\begin{array}{l} \left| R _ {n} (x) \right| = \left| \frac {1}{n !} (- 1) ^ {n} \frac {n !}{(1 + \theta x) ^ {n + 1}} (1 - \theta) ^ {n} x ^ {n + 1} \right| \\ = \frac {1}{1 + \theta x} \left(\frac {1 - \theta}{1 + \theta x}\right) ^ {n} | x | ^ {n + 1}, 0 \leq \theta \leq 1. \\ \end{array}
$$

因 $-1 < x < 0$ , 故 $1 - \theta \leq 1 + \theta x$ , 即 $0 \leq \frac{1 - \theta}{1 + \theta x} \leq 1$ . 所以 $|R_n(x)| \leq \frac{|x|^{n+1}}{1 - |x|} \to 0 (n \to \infty)$ . 这就证得在 $(-1, 1]$ 上 $\ln(1 + x)$ 的幂级数展开式就是 (5).

将 (5) 中 $x$ 换成 $x - 1$ , 就得到函数 $f(x) = \ln x$ 在 $x = 1$ 处的泰勒展开式:

$$
\ln x = (x - 1) - \frac {(x - 1) ^ {2}}{2} + \dots + (- 1) ^ {n - 1} \frac {(x - 1) ^ {n}}{n} + \dots ,
$$

其收敛域为 $(0,2]$ .

解1）当 $\alpha$ 为正整数时，就是例2.

下面讨论 $\alpha$ 不等于正整数时的情形, Case 1, $\alpha > 1$ . 这时

$$
f ^ {(n)} (x) = \alpha (\alpha - 1) \dots (\alpha - n + 1) (1 + x) ^ {\alpha - n}, \quad n = 1, 2, \dots ,
$$

$$
f ^ {(n)} (0) = \alpha (\alpha - 1) \dots (\alpha - n + 1), \qquad n = 1, 2, \dots ,
$$

$$
\boxed {f ^ {(n + 1)} (x) = \alpha (\alpha - 1) \dots (\alpha - n) (1 + x) ^ {\alpha - n - 1}, \qquad n = 1, 2, \dots ,}
$$

于是 $f(x)$ 的麦克劳林级数是

$$
1 + \alpha x + \frac {\alpha (\alpha - 1)}{2 !} x ^ {2} + \dots + \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1)}{n !} x ^ {n} + \dots . \tag {6}
$$

运用比式法, 可得 (6) 的收敛半径 R = 1.

在 $x \in (-1, 1)$ 内考察它的柯西型余项

$$
R _ {n} (x) = \frac {\alpha (\alpha - 1) \cdots (\alpha - n)}{n !} x ^ {n + 1} \left(\frac {1 - \theta}{1 + \theta x}\right) ^ {n} (1 + \theta x) ^ {\alpha - 1},
$$

由比式判别法, $0 \leq \theta \leq 1$ 级数 $\sum_{n=0}^{\infty} \frac{\alpha(\alpha-1) \cdots (\alpha-n)}{n!} x^{n+1}$ 当 $|x| < 1$ 时收敛, 故有

$$
\lim _ {n \to \infty} \frac {\alpha (\alpha - 1) \cdots (\alpha - n)}{n !} x ^ {n + 1} = 0.
$$

又 $x > -1$ ，有 $1 + \theta x\geq 1 - \theta$ ，且 $0\leq \frac{1 - \theta}{1 + \theta x}\leq 1,$ 从而有 $\left(\frac{1 - \theta}{1 + \theta x}\right)^n\leq 1$

再当 $|x| < 1$ 时，有 $0 < (1 + \theta x)^{\alpha - 1} < (1 + |x|)^{\alpha - 1} \leq 2^{\alpha - 1}$ .

于是当 $\alpha > 1$ 时 $(1 + \theta x)^{\alpha - 1}$ 是与 $n$ 无关的有界量；

Case 2: 当 $\alpha < 1$ 时, 也有同样结论.

综上所述，当 $|x| < 1$ 时，

$$
\lim _ {n \to \infty} R _ {n} (x) = 0.
$$

所以在 $(-1,1)$ 上 $f(x)=(1+x)^{\alpha}$ 的展开式为

$$
(1 + x) ^ {\alpha} = 1 + \alpha x + \frac {\alpha (\alpha - 1)}{2 !} x ^ {2} + \dots + \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1)}{n !} x ^ {n} + \dots , \tag {7}
$$

对于收敛区间端点的情形，与 $\alpha$ 的取值有关：

1) 当 $\alpha \leq -1$ 时, 收敛域为 $(-1, 1)$ ;  
2) 当 $-1 < \alpha < 0$ 时, 收敛域为 $(-1, 1]$ ;  
3) 当 $\alpha > 0$ 时, 收敛域为 $[-1, 1]$ .

当 (7) 式

$$
(1 + x) ^ {\alpha} = 1 + \alpha x + \frac {\alpha (\alpha - 1)}{2 !} x ^ {2} + \dots + \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1)}{n !} x ^ {n} + \dots , \tag {7}
$$

中 $\alpha = -1$ 时就得到

$$
\frac {1}{1 + x} = 1 - x + x ^ {2} + \dots + (- 1) ^ {n} x ^ {n} + \dots , x \in (- 1, 1). \tag {8}
$$

当 $\alpha = -\frac{1}{2}$ 时得到

$$
\frac {1}{\sqrt {1 + x}} = 1 - \frac {1}{2} x + \frac {1 \cdot 3}{2 \cdot 4} x ^ {2} - \frac {1 \cdot 3 \cdot 5}{2 \cdot 4 \cdot 6} x ^ {3} + \dots , x \in (- 1, 1 ]. \tag {9}
$$

对于收敛区间端点的情形，与 $\alpha$ 的取值有关：

1) 当 $\alpha \leq -1$ 时, 收敛域为 $(-1, 1)$ ;  
2) 当 $-1 < \alpha < 0$ 时, 收敛域为 $(-1, 1]$ ;  
3) 当 $\alpha > 0$ 时, 收敛域为 $[-1, 1]$ .

当 (7) 式

$$
(1 + x) ^ {\alpha} = 1 + \alpha x + \frac {\alpha (\alpha - 1)}{2 !} x ^ {2} + \dots + \frac {\alpha (\alpha - 1) \cdots (\alpha - n + 1)}{n !} x ^ {n} + \dots , \tag {7}
$$

中 $\alpha = -1$ 时就得到

$$
\frac {1}{1 + x} = 1 - x + x ^ {2} + \dots + (- 1) ^ {n} x ^ {n} + \dots , x \in (- 1, 1). \tag {8}
$$

当 $\alpha = -\frac{1}{2}$ 时得到

$$
\frac {1}{\sqrt {1 + x}} = 1 - \frac {1}{2} x + \frac {1 \cdot 3}{2 \cdot 4} x ^ {2} - \frac {1 \cdot 3 \cdot 5}{2 \cdot 4 \cdot 6} x ^ {3} + \dots , x \in (- 1, 1 ]. \tag {9}
$$

# 间接展开法

前面的展开幂级数的方法, 称为直接展开法.

一般来说, 只有比较简单的函数, 其幂级数展开式能用直接展开法求得. 在更多情况下, 可以从已知的展开式出发, 通过变量代换、四则运算或逐项求导、逐项求积等方法, 间接地求得函数的幂级数展开式.

根据幂级数展开式的惟一性, 不管用什么方法得到的幂级数的系数都是一样的. 这就是间接展开的根据.

# 例 (7)

以 $x^{2}$ 与 $-x^{2}$ 分别代入 (8) 与 (9) 式, 可得

$$
\frac {1}{1 + x ^ {2}} = 1 - x ^ {2} + \dots + (- 1) ^ {n} x ^ {2 n} + \dots , (- 1, 1), \tag {10}
$$

$$
\frac {1}{\sqrt {1 - x ^ {2}}} = 1 + \frac {1}{2} x ^ {2} + \frac {1 \cdot 3}{2 \cdot 4} x ^ {4} + \dots , (- 1, 1). \tag {11}
$$

对 (10)、(11) 分别逐项求积可得

$$
\arctan x = \int_ {0} ^ {x} \frac {1}{1 + t ^ {2}} \mathrm{d} t = x - \frac {x ^ {3}}{3} + \frac {x ^ {5}}{5} + \dots
$$

$$
\begin{array}{l} \arcsin x = \int_ {0} ^ {x} \frac {1}{\sqrt {1 - t ^ {2}}} \mathrm{d} t = (- 1) ^ {n} \frac {x ^ {2 n + 1}}{2 n + 1} + \dots \\ = x + \frac {1}{2} \frac {x ^ {3}}{3} + \frac {1 \cdot 3}{2 \cdot 4} \cdot \frac {x ^ {5}}{5} + \frac {1 \cdot 3 \cdot 5}{2 \cdot 4 \cdot 6} \cdot \frac {x ^ {7}}{7} + \dots \\ \end{array}
$$

熟练掌握某些初等函数的展开式, 特别是例 3-例 7 的结果, 对于用间接方法求幂级数展开十分方便.

# 例 (8)

求 $(1-x)\ln(1-x)$ 在 x=0 处的幂级数展开式.

解 利用 $\ln(1+x)=\sum_{n=1}^{\infty}(-1)^{n-1}\frac{x^{n}}{n},x\in(-1,1]$ ，得

$$
\ln (1 - x) = - \sum_ {n = 1} ^ {\infty} \frac {x ^ {n}}{n}, \qquad x \in [ - 1, 1)
$$

因此 $(1-x)\ln(1-x)=(1-x)\left(-\sum_{n=1}^{\infty}\frac{x^{n}}{n}\right)$

$$
\begin{array}{l} = - \sum_ {n = 1} ^ {\infty} \frac {x ^ {n}}{n} + \sum_ {n = 1} ^ {\infty} \frac {x ^ {n + 1}}{n} = - x - \sum_ {n = 2} ^ {\infty} \frac {x ^ {n}}{n} + \sum_ {n = 2} ^ {\infty} \frac {x ^ {n}}{n - 1} \\ = - x + \sum_ {n = 2} ^ {\infty} \frac {x ^ {n}}{n (n - 1)}, \qquad x \in [ - 1, 1). \\ \end{array}
$$

由于 $-x + \sum_{n=2}^{\infty} \frac{x^n}{n(n-1)}$ 的收敛域为 $[-1, 1]$ , 严格地讲 $(1 - x) \ln(1 - x)$ 只是它在 $[-1, 1)$ 上的和函数.

而当 $x = 1$ 时， $-x + \sum_{n=2}^{\infty} \frac{x^n}{n(n-1)}$ 的和是0, 所以

$$
- x + \sum_ {n = 2} ^ {\infty} \frac {x ^ {n}}{n (n - 1)} = \left\{ \begin{array}{l l} (1 - x) \ln (1 - x), & x \in [ - 1, 1), \\ 0, & x = 1. \end{array} \right.
$$

用类似方法可得

$$
\ln \frac {1 + x}{1 - x} = 2 \sum_ {n = 1} ^ {\infty} \frac {x ^ {2 n + 1}}{2 n + 1}, \quad x \in (- 1, 1) \tag {13}
$$

# 例 (9)

计算 $\ln 2$ 的近似值, 精确到 0.0001.

解 方法 1. 可以在展开式 $\ln(1+x)=\sum_{n=1}^{\infty}(-1)^{n-1}\frac{x^{n}}{n}$ 中令 x=1, 得 $\ln2=\sum_{n=1}^{\infty}\frac{(-1)^{n-1}}{n}$ .
这是一个交错级数, 故有 $|R_{n}(x)| < \frac{1}{n+1}$ .

为了误差小于 0.0001，就必须计算级数前 10,000 项的和，收敛得太慢.

方法 2.

$$
\ln \frac {1 + x}{1 - x} = 2 \sum_ {n = 1} ^ {\infty} \frac {x ^ {2 n + 1}}{2 n + 1}, \quad x \in (- 1, 1) \tag {13}
$$

令 $\frac{1+x}{1-x}=2$ ，得 $x=\frac{1}{3}$ ，代入 (13) 式，有

$$
\ln 2 = 2 \left(\frac {1}{3} + \frac {1}{3} \cdot \frac {1}{3 ^ {3}} + \dots + \frac {1}{2 n + 1} \cdot \frac {1}{3 ^ {2 n + 1}} + \dots\right)
$$

估计余项:

$$
\begin{array}{l} 0 <   R _ {n} = 2 \left(\frac {1}{2 n + 1} \cdot \frac {1}{3 ^ {2 n + 1}} + \frac {1}{2 n + 3} \cdot \frac {1}{3 ^ {2 n + 3}} + \dots\right) \\ <   \frac {2}{(2 n + 1) \cdot 3 ^ {2 n + 1}} \left(1 + \frac {1}{3 ^ {2}} + \frac {1}{3 ^ {4}} + \dots\right) \\ = \frac {2}{(2 n + 1) \cdot 3 ^ {2 n + 1}} \cdot \frac {1}{1 - \frac {1}{3 ^ {2}}} = \frac {1}{4 (2 n + 1) \cdot 3 ^ {2 n - 1}} \\ \end{array}
$$

取 n=4, 有 $0<R_{4}<\frac{1}{4\cdot9\cdot3^{7}}=\frac{1}{78732}<0.0001$ ,

因此 $\ln 2\approx 2\left(\frac{1}{3} +\frac{1}{3}\cdot \frac{1}{3^3} +\frac{1}{5}\cdot \frac{1}{3^5} +\frac{1}{7}\cdot \frac{1}{3^7}\right) = 2(0.33333 + 0.02135 + 0.00082 + 0.00007) =$ 0.6931.

# 怎样用幂级数形式表示某些非初等函数

初等函数（基本函数）是由常函数、幂函数、指数函数、对数函数、三角函数和反三角函数等经过有限次的有理运算（加、减、乘、除、乘方、开方）及有限次函数复合所产生、并且在定义域上能用一个方程式表示的函数。

一般地，分段函数不是初等函数，因为在这些分段函数的定义域上不能用一个解析式表示。

例 (10)

用间接方法求非初等函数 $F(x) = \int_0^x\mathrm{e}^{-t^2}\mathrm{d}t$ 的幂级数展开式.

![](images/f7df7114e83e659b309d046f799142c0198c99c5c9fb1a804813842fe7abf06d.jpg)

<details>
<summary>line</summary>

| x | y (n=0) | y (n=3) | y (n=5) | y (n=1) |
|---|---|---|---|---|
| -2 | ~0.8 | ~0.6 | ~0.4 | ~-0.6 |
| -1 | ~0.2 | ~0.3 | ~0.2 | ~-0.7 |
| 0 | 0 | 0 | 0 | 0 |
| 1 | ~0.8 | ~0.9 | ~0.8 | ~-0.5 |
| 2 | ~0.2 | ~0.6 | ~0.6 | ~-0.3 |
| 3 | ~-0.2 | ~0.3 | ~0.4 | ~-0.1 |
| 4 | ~-0.8 | ~0.1 | ~0.2 | ~0.1 |
| 5 | ~-1.2 | ~-0.1 | ~0.1 | ~0.3 |
| 6 | ~-1.6 | ~-0.3 | ~0.0 | ~0.5 |
| 7 | ~-2.0 | ~-0.5 | ~-0.1 | ~0.7 |
| 8 | ~-2.4 | ~-0.7 | ~-0.3 | ~0.9 |
| 9 | ~-2.8 | ~-0.9 | ~-0.5 | ~1.1 |
| 10 | ~-3.2 | ~-1.1 | ~-0.7 | ~1.3 |
| 11 | ~-3.6 | ~-1.3 | ~-0.9 | ~1.5 |
| 12 | ~-4.0 | ~-1.5 | ~-1.1 | ~1.7 |
| 13 | ~-4.4 | ~-1.7 | ~-1.3 | ~1.9 |
| 14 | ~-4.8 | ~-1.9 | ~-1.5 | ~2.1 |
| 15 | ~-5.2 | ~-2.1 | ~-1.7 | ~2.3 |
| 16 | ~-5.6 | ~-2.3 | ~-1.9 | ~2.5 |
| 17 | ~-6.0 | ~-2.5 | ~-2.1 | ~2.7 |
| 18 | ~-6.4 | ~-2.7 | ~-2.3 | ~2.9 |
| 19 | ~-6.8 | ~-2.9 | ~-2.5 | ~3.1 |
| 20 | ~-7.2 | ~-3.1 | ~-2.7 | ~3.3 |
| 21 | ~-7.6 | ~-3.3 | ~-2.9 | ~3.5 |
| 22 | ~-8.0 | ~-3.5 | ~-3.1 | ~3.7 |
| 23 | ~-8.4 | ~-3.7 | ~-3.3 | ~3.9 |
| 24 | ~-8.8 | ~-3.9 | ~-3.5 | ~4.1 |
| 25 | ~-9.2 | ~-4.1 | ~-3.7 | ~4.3 |
| 26 | ~-9.6 | ~-4.3 | ~-3.9 | ~4.5 |
| 27 | ~-10.0 | ~-4.5 | ~-4.1 | ~4.7 |
| 28 | ~-10.4 | ~-4.7 | ~-4.3 | ~4.9 |
| 29 | ~-10.8 | ~-4.9 | ~-4.5 | ~5.1 |
| 30+/-∞, n=0, n=3, n=5, y=F(x), n=1
</details>

解 以 $-x^{2}$ 代替 $e^{x}$ 的展开式中的 x，得

$$
\mathrm{e} ^ {- x ^ {2}} = 1 - \frac {x ^ {2}}{1 !} + \frac {x ^ {4}}{2 !} - \dots + \frac {(- 1) ^ {n} x ^ {2 n}}{n !} + \dots , - \infty <   x <   + \infty .
$$

再逐项求积, 就得到 $F(x)$ 在 $(-∞,+∞)$ 上的展开式:

$$
\begin{array}{l} F (x) = \int_ {0} ^ {x} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t \\ = x - \frac {1}{1 !} \frac {x ^ {3}}{3} + \frac {1}{2 !} \frac {x ^ {5}}{5} + \dots + \frac {(- 1) ^ {n}}{n !} \frac {x ^ {2 n + 1}}{2 n + 1} + \dots \\ \end{array}
$$

# 复习思考题

1. 设幂级数 $\sum_{n=0}^{\infty}a_{n}x^{n}$ 在 $(-R,R)$ 的和函数为 $f(x)$ ，问 $f(x)$ 在 x=0 处的幂级数展开式是什么？

2. 设函数 $f(x)$ 在 $(-R, R)$ 上的幂级数展开式为

$$
f (x) = f (0) + f ^ {\prime} (0) x + \frac {f ^ {\prime \prime} (0)}{2 !} x ^ {2} + \dots + \frac {f ^ {(n)} (0)}{n !} x ^ {n} + \dots
$$

若上式右边的幂级数在 $x = R$ (或 $x = -R$ ) 收敛, 能否得出上式在 $x = R$ 或 $(x = -R)$ 成立? (结合例8进行讨论)

作业

P. 64, 2 单, 3 单

# 数学分析

# 2024-2025 (2)

# 沈超敏

计算机科学与技术学院

cmshen@cs.ecnu.edu.cn

助教: 陈叶飞、李雅萱

# - 二项式定理

https://www.bilibili.com/video/BV1RDDqYcE9i/?spm\_id\_from=333.337.search-call.click&vd\_source=3ba914be1a1873f117e16d8c97c2d1a0

# - Taylor

https://www.bilibili.com/video/BV1pkxDeqEya?spm\_id\_from=333.788.videopod.sections&vd\_source=3ba914be1a1873f117e16d8c97c2d1a0

# 第十五章 傅里叶级数 §1 傅里叶级数

① 三角级数·正交函数系  
② 以 $2\pi$ 为周期的函数的傅里叶级数  
③ 收敛定理

一个函数能表示成幂级数给研究函数带来便利, 但对函数的要求很高 (无限次可导).

如果函数没有这么好的性质, 能否也可以用一些简单而又熟悉的函数组成的级数来表示该函数呢? 这就是将要讨论的傅里叶级数.

傅里叶级数在数学、物理学和工程技术中都有着非常广泛的应用, 是又一类重要的级数.

# 三角级数·正交函数系

在科学实验与工程技术的某些现象中，常会碰到一种周期运动。最简单的周期运动，可用正弦函数

$$
y = A \sin (\omega x + \varphi) \tag {1}
$$

来描述. 由 (1) 所表达的周期运动也称为简谐振动, 其中 $A$ 为振幅. $\varphi$ 为初相角, $\omega$ 为角频率, 于是简谐振动 $y$ 的周期是 $T = \frac{2\pi}{\omega}$ .

较为复杂的周期运动，则常常是几个简谐振动

$$
y _ {k} = A _ {k} \sin (k \omega x + \varphi_ {k}), k = 1, 2, \dots , n
$$

的叠加:

$$
y = \sum_ {k = 1} ^ {n} y _ {k} = \sum_ {k = 1} ^ {n} A _ {k} \sin (k \omega x + \varphi_ {k}). \tag {2}
$$

由于简谐振动 $y_{k}$ 的周期为 $\frac{T}{k}\left(T=\frac{2\pi}{\omega}\right), k=1,2,\cdots,n,$ 所以函数 (2) 周期为 T.
对无穷多个简谐振动进行叠加就得到函数项级数

$$
A _ {0} + \sum_ {n = 1} ^ {\infty} A _ {n} \sin (n \omega x + \varphi_ {n}). \tag {3}
$$

若 (3) 收敛, 则它所描述的是更为一般的周期运动现象.

对于级数 (3), 只须讨论 $\omega = 1$ (如果 $\omega \neq 1$ 可用 $\omega x$ 代换 $x$ ) 的情形. 由于

$$
\boxed {\sin (n x + \varphi_ {n}) = \sin \varphi_ {n} \cos n x + \cos \varphi_ {n} \sin n x,}
$$

所以

$$
A _ {0} + \sum_ {n = 1} ^ {\infty} A _ {n} \sin (n x + \varphi_ {n}) = A _ {0} + \sum_ {n = 1} ^ {\infty} \left(A _ {n} \sin \varphi_ {n} \cos n x + A _ {n} \cos \varphi_ {n} \sin n x\right). \tag {$3^{\prime$}}
$$

记 $A_{0}=\frac{a_{0}}{2},A_{n}\sin\varphi_{n}=a_{n},A_{n}\cos\varphi_{n}=b_{n},n=1,2,\cdots$ ，则级数 $(3')$ 就可写成

$$
\frac {a _ {0}}{2} \cdot 1 + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right). \tag {4}
$$

它是由三角函数列（也称为三角函数系）

$$
1, \cos x, \sin x, \cos 2 x, \sin 2 x, \dots , \cos n x, \sin n x, \dots \tag {5}
$$

所产生的一般形式的三角级数. 容易验证, 若三角级数 (4) 收敛, 则它的和一定是一个以 $2\pi$ 为周期的函数. 关于三角级数 (4) 的收敛性有如下定理:

# 定理 (15.1)

若级数 $\frac{|a_0|}{2} +\sum_{n = 1}^{\infty}\left(|a_n| + |b_n|\right)$ 收敛，则级数（4）

$$
\frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right). \tag {4}
$$

在整个数轴上绝对收敛且一致收敛.

证 对任何实数 $x$ ，由于 $|a_{n} \cos nx + b_{n} \sin nx| \leq |a_{n}| + |b_{n}|$ ，根据优级数判别法，就得到本定理的结论.

# 定理 (15.1)

若级数 $\frac{|a_0|}{2} +\sum_{n = 1}^{\infty}\left(|a_n| + |b_n|\right)$ 收敛，则级数（4）

$$
\frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right). \tag {4}
$$

在整个数轴上绝对收敛且一致收敛.

证 对任何实数 $x$ ，由于 $|a_{n} \cos nx + b_{n} \sin nx| \leq |a_{n}| + |b_{n}|$ ，根据优级数判别法，就得到本定理的结论.

为进一步研究三角级数 (4) 的收敛性, 先讨论三角函数系 (5)

$$
1, \cos x, \sin x, \cos 2 x, \sin 2 x, \dots , \cos n x, \sin n x, \dots \tag {5}
$$

的特性.

三角级数系 (5) 中, 1) 所有函数有共同的周期 $2 \pi$ ,

2) 任何两个不相同的函数的乘积在 $[- \pi, \pi]$ 上的积分等于零，即

$$
\int_ {- \pi} ^ {\pi} 1 \cdot \cos n x d x = \int_ {- \pi} ^ {\pi} 1 \cdot \sin n x d x = 0 \tag {6}
$$

$$
\left. \begin{array}{l l} \int_ {- \pi} ^ {\pi} \cos m x \cos n x d x = 0 & (m \neq n), \\ \int_ {- \pi} ^ {\pi} \sin m x \sin n x d x = 0 & (m \neq n), \\ \int_ {- \pi} ^ {\pi} \cos m x \sin n x d x = 0 \end{array} \right\} \tag {7}
$$

而 (5) 中任何一个函数的平方在 $[- \pi, \pi]$ 上的积分都不等于零，即

$$
\left. \begin{array}{l} \int_ {- \pi} ^ {\pi} \cos^ {2} n x d x = \int_ {- \pi} ^ {\pi} \sin^ {2} n x \mathrm{d} x = \pi \\ \int_ {- \pi} ^ {\pi} 1 ^ {2} \mathrm{d} x = 2 \pi \end{array} \right\} \tag {8}
$$

$$
\begin{array}{l} \sin A \sin B = \frac {1}{2} [ \cos (A - B) - \cos (A + B) ] \\ \cos A \cos B = \frac {1}{2} [ \cos (A - B) + \cos (A + B) ] \\ \sin A \cos B = \frac {1}{2} [ \sin (A + B) + \sin (A - B) ] \\ \end{array}
$$

# 和差化积的推导

$$
e ^ {i x} = \cos x + i \sin x, \quad e ^ {- i x} = \cos x - i \sin x
$$

于是

$$
\cos x = \frac {e ^ {i x} + e ^ {- i x}}{2}, \quad \sin x = \frac {e ^ {i x} - e ^ {- i x}}{2 i}
$$

下面分别代入。

# 1. 推 $\cos A \cos B$

$$
\cos A \cos B = \frac {e ^ {i A} + e ^ {- i A}}{2} \cdot \frac {e ^ {i B} + e ^ {- i B}}{2}
$$

展开：

$$
\cos A \cos B = \frac {1}{4} \left(e ^ {i (A + B)} + e ^ {i (A - B)} + e ^ {- i (A - B)} + e ^ {- i (A + B)}\right)
$$

分组：

$$
\cos A \cos B = \frac {1}{2} \left(\frac {e ^ {i (A - B)} + e ^ {- i (A - B)}}{2} + \frac {e ^ {i (A + B)} + e ^ {- i (A + B)}}{2}\right)
$$

即

$$
\boxed {\cos A \cos B = \frac {1}{2} [ \cos (A - B) + \cos (A + B) ]}
$$

若两个函数 $\varphi$ 与 $\psi$ 在 $[a, b]$ 上可积, 且

$$
\int_ {a} ^ {b} \varphi (x) \psi (x) \mathrm{d} x = 0
$$

则称 $\varphi$ 与 $\psi$ 在 $[a, b]$ 上是正交的，或在 $[a, b]$ 上具有正交性。由此三角函数系(5)在 $[- \pi, \pi]$ 上具有正交性。或者说(5)是正交函数系。

# 以 $2\pi$ 为周期的函数的傅里叶级数

现应用三角函数系 (5) 的正交性, 讨论三角级数 (4) 的和函数 $f$ 与级数 (4) 的系数 $a_0, a_n, b_n$ 之间的关系.

# 定理 (15.2)

若在整个数轴上

$$
f (x) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right) \tag {9}
$$

且等式右边级数一致收敛，则有如下关系式：

$$
a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos n x \mathrm{d} x, n = 0, 1, 2, \dots , \tag {10a}
$$

$$
b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \sin n x \mathrm{d} x, n = 1, 2, \dots , \tag {10b}
$$

证 由定理条件, 函数 $f$ 在 $[- \pi, \pi]$ 上连续且可积. 对 (9) 式

$$
f (x) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right) \tag {9}
$$

逐项积分得

$$
\int_ {- \pi} ^ {\pi} f (x) \mathrm{d} x = \frac {a _ {0}}{2} \int_ {- \pi} ^ {\pi} \mathrm{d} x + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \int_ {- \pi} ^ {\pi} \cos n x \mathrm{d} x + b _ {n} \int_ {- \pi} ^ {\pi} \sin n x \mathrm{d} x\right).
$$

由关系式 (6) 知, 上式右边括号内的积分都等于零. 所以 $\int_{-\pi}^{\pi} f(x) \mathrm{d}x = \frac{a_0}{2} \cdot 2\pi = a_0\pi$ , 即

$$
a _ {0} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \mathrm{d} x.
$$

又以 $\cos kx$ 乘 (9) 式两边 (k 为正整数), 得

$$
f (x) \cos k x = \frac {a _ {0}}{2} \cos k x + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x \cos k x + b _ {n} \sin n x \cos k x\right). \tag {11}
$$

从第十三章 §1 习题 4 知道, 由级数 (9) 一致收敛, 可得级数 (11) 也一致收敛. 于是对级数 (11) 逐项求积, 有

$$
\begin{array}{l} \int_ {- \pi} ^ {\pi} f (x) \cos k x d x = \frac {a _ {0}}{2} \int_ {- \pi} ^ {\pi} \cos k x \mathrm{d} x \\ + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \int_ {- \pi} ^ {\pi} \cos n x \cos k x \mathrm{d} x + b _ {n} \int_ {- \pi} ^ {\pi} \sin n x \cos k x \mathrm{d} x\right). \\ \end{array}
$$

由三角函数的正交性, 右边除了以 $a_{k}$ 为系数的那一项积分

$$
\int_ {- \pi} ^ {\pi} \cos^ {2} k x d x = \pi
$$

外, 其他各项积分都等于 0, 于是得出:

$$
\int_ {- \pi} ^ {\pi} f (x) \cos k x d x = a _ {k} \pi \quad (k = 1, 2, \dots).
$$

即

$$
a _ {k} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos k x d x \quad (k = 1, 2, \dots).
$$

同理, (9) 式两边乘以 $\sin kx$ ，并逐项积分，可得

$$
b _ {k} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \sin k x \mathrm{d} x \quad (k = 1, 2, \dots).
$$

由此可知, 若 $f$ 是以 $2\pi$ 为周期且在 $[- \pi, \pi]$ 上可积的函数, 则可按公式 (10) 计算出 $a_{n}$ 和 $b_{n}$ , 它们称为函数 $f$ (关于三角函数系 (5)) 的傅里叶系数.

以傅里叶系数为系数的三角级数 (9) 称为 $f$ (关于三角函数系) 的傅里叶级数, 记作

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right). \tag {12}
$$

这里记号“\~”表示上式右边是左边函数的傅里叶级数.

由定理 15.2 知道: 若 (9) 式右边的三角级数在整个数轴上一致收敛于和函数 $f$ , 则此三角级数就是 $f$ 的傅里叶级数, 即此时 (12) 式中的记号 “\~” 可换为等号.

以傅里叶系数为系数的三角级数 (9) 称为 $f$ (关于三角函数系) 的傅里叶级数, 记作

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right). \tag {12}
$$

这里记号“\~”表示上式右边是左边函数的傅里叶级数.

由定理 15.2 知道: 若 (9) 式右边的三角级数在整个数轴上 一致收敛于和函数 $f$ , 则此三角级数就是 $f$ 的傅里叶级数, 即此时 (12) 式中的记号 “\~” 可换为 等号.

然而, 若从以 $2\pi$ 为周期且在 $[- \pi, \pi]$ 上可积的函数 $f$ 出发, 按公式 (10) 求出其傅里叶系数并得到傅里叶级数 (12), 这时还需讨论此级数是否收敛.

如果收敛, 是否收敛于 $f$ 本身. 这就是下一段所要叙述的内容.

# 收敛定理

# 定理 (15.3 傅里叶级数收敛定理)

若以 $2\pi$ 为周期的函数 $f$ 在 $[- \pi, \pi]$ 上按段光滑，则在每一点 $x \in [-\pi, \pi]$ , $f$ 的傅里叶级数 (12)

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right). \tag {12}
$$

收敛于 $f$ 在点 $x$ 的左、右极限的算术平均值，即

$$
{\frac {f (x + 0) + f (x - 0)}{2}} = {\frac {a _ {0}}{2}} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right),
$$

其中 $a_{n}, b_{n}$ 为 $f$ 的傅里叶系数.

定理的证明将在以后中进行.

注 尽管傅里叶级数的收敛性质不如幂级数，但它对函数的要求却比幂级数要低得多，所以应用更广．而且即将看到函数周期性的要求也可以去掉.

# 概念解释

1. 若 $f$ 的导函数在 $[a, b]$ 上连续, 则称 $f$ 在 $[a, b]$ 上光滑.  
2. 如果定义在 $[a, b]$ 上函数 $f$ 至多有有限个第一类间断点（左右极限都存在且有限），其导函数在 $[a, b]$ 上除了至多有限个点外都存在且连续，并且在这有限个点上导函数 $f'$ 的左、右极限存在，则称 $f$ 在 $[a, b]$ 上按段光滑.

在 $[a, b]$ 上按段光滑的函数 $f$ , 有如下重要性质:

(i) f 在 $[a, b]$ 上可积.

(ii) 在 $[a, b]$ 上每一点都存在 $f(x \pm 0)$ ，如果在不连续点补充定义 $f(x) = f(x + 0)$ ，或 $f(x) = f(x - 0)$ ，则还有

$$
\lim _ {t \rightarrow 0 ^ {+}} \frac {f (x + t) - f (x + 0)}{t} = f ^ {\prime} (x + 0) \tag {13}
$$

$$
\lim _ {t \to 0 ^ {+}} \frac {f (x - t) - f (x - 0)}{- t} = f ^ {\prime} (x - 0)
$$

(iii) 在补充定义 $\xi_0'$ 在 $[a, b]$ 上那些至多有限个不存在导数的点上的值后（仍记为 $f'$ ， $f'$ 在 $[a, b]$ 上可积。从几何图形上讲，在区间 $[a, b]$ 上按段光滑光滑函数，是由有限个光滑弧段所组成，它至多有有限个第一类间断点

![](images/94a27ea4ae3d34b22ba8babc5dacad8f9326bcd43179ce70f60ebc358dd663f7.jpg)

<details>
<summary>line</summary>

| x    | y     |
| ---- | ----- |
| x₁   | ∞     |
| x₂   | ∞     |
| x₃   | ∞     |
| x₄   | ∞     |
| b    | ∞     |
</details>

图15-1

收敛定理指出，f 的傅里叶级数在点 x 处收敛于 f 在该点的左、右极限的算术平均值 $\frac{f(x+0)+f(x-0)}{2}$ ;

而当 f 在点 x 连续时，则有

$$
\frac {f (x + 0) + f (x - 0)}{2} = f (x),
$$

即此时 f 的傅里叶级数收敛于 $f(x)$ . 这样便有

# 推论

若 $f$ 是以 $2\pi$ 为周期的连续函数, 且在 $[- \pi, \pi]$ 上按段光滑, 则 $f$ 的傅里叶级数在 $(- \infty, + \infty)$ 上收敛于 $f$ .

# 注

1. 根据收敛定理的假设, $f$ 是以 $2\pi$ 为周期的函数, 所以系数公式 (10) 中的积分区间 $[- \pi, \pi]$ 可以改为长度为 $2\pi$ 的任何区间, 而不影响 $a_{n}, b_{n}$ 的值:

$$
a _ {n} = \frac {1}{\pi} \int_ {c} ^ {c + 2 \pi} f (x) \cos n x \mathrm{d} x \quad n = 0, 1, 2, \dots , \tag {$10^{\prime$}}
$$

$$
b _ {n} = \frac {1}{\pi} \int_ {c} ^ {c + 2 \pi} f (x) \sin n x d x \quad n = 1, 2, \dots
$$

其中 c 为任何实数.

2. 在具体讨论函数的傅里叶级数展开式时, 经常只给出函数在 $(- \pi, \pi]$ (或 $[- \pi, \pi)$ ) 上的解析式, 但应理解为它是定义在整个数轴上以 $2 \pi$ 为周期的函数, 即函数本身不一定是定义在整个数轴上的周期函数, 但我们认为它是周期函数. 如 $f$ 为 $(- \pi, \pi]$ 上的解析表达式, 那么周期延拓后的函数为

$$
\hat {f} (x) = \left\{ \begin{array}{l l} f (x), & x \in (- \pi , \pi ] \\ f (x - 2 k \pi), & x \in ((2 k - 1) \pi , (2 k + 1) \pi ] \quad \text { for } \quad k = \pm 1, \pm 2, \dots \end{array} \right.
$$

因此当笼统地说函数的傅里叶级数时就是指函数 $\hat{f}$ 的傅里叶级数. 如图15-2所示.

![](images/216d3f41f985cf8208fc15f0e5ecdd59685f1204c04102b5397e91669bf9eaa8.jpg)

<details>
<summary>line</summary>

| x       | y = f(x) |
| ------- | -------- |
| -3π     | ~0       |
| -π      | ~0       |
| 0       | ~0       |
| π       | ~0       |
| 3π      | ~0       |
| 5π      | ~0       |
</details>

图15-2 实线与虚线的全体表示 $y = f(x)$

# 例 (1)

设 $f(x) = \left\{ \begin{array}{ll}x, & 0\leq x\leq \pi ,\\ 0, & -\pi <  x <   0, \end{array} \right.$ 求 $f$ 傅里叶级数展开式.

解 函数 f 及其周期延拓后的图像如图 15-3 所示,

![](images/57785af2ea83eaa8e125359f0749e5c7390b76b797828e4fc5b059d29104de82.jpg)

<details>
<summary>line</summary>

| x       | y = f(x) |
| ------- | -------- |
| -3π     | 0        |
| -2π     | π        |
| -π      | π        |
| 0       | 0        |
| π       | π        |
| 2π      | π        |
| 3π      | π        |
| 4π      | 0        |
| 5π      | π        |
</details>

图15-3

显然 f 是按段光滑的. 故由傅里叶级数收敛定理, 它可以展开成傅里叶级数.

由于

当 $n \geq 1$ 时，

$$
a _ {0} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \mathrm{d} x = \frac {1}{\pi} \int_ {0} ^ {\pi} x \mathrm{d} x = \frac {\pi}{2},
$$

$$
\begin{array}{l} a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos n x \mathrm{d} x = \frac {1}{\pi} \int_ {0} ^ {\pi} x \cos n x \mathrm{d} x \\ = \left. \frac {1}{n \pi} x \sin n x \right| _ {0} ^ {\pi} - \frac {1}{n \pi} \int_ {0} ^ {\pi} \sin n x d x = \left. \frac {1}{n ^ {2} \pi} \cos n x \right| _ {0} ^ {\pi} \\ = \frac {1}{n ^ {2} \pi} (\cos n \pi - 1) = \left\{ \begin{array}{l l} - \frac {2}{n ^ {2} \pi}, & \text {当} n \text {为奇数,} \\ 0, & \text {当} n \text {为偶数,} \end{array} \right. \\ \end{array}
$$

$$
\begin{array}{l} b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \sin n x \mathrm{d} x = \frac {1}{\pi} \int_ {0} ^ {\pi} x \sin n x \mathrm{d} x \\ = - \left. \frac {1}{n \pi} x \cos n x \right| _ {0} ^ {\pi} + \frac {1}{n \pi} \int_ {0} ^ {\pi} \cos n x d x \\ = \frac {(- 1) ^ {n + 1}}{n} + \frac {1}{n ^ {2} \pi} \int_ {0} ^ {\pi} \cos n x d x = \frac {(- 1) ^ {n + 1}}{n}, \\ \end{array}
$$

所以在开区间 $(-\pi, \pi)$ 上

$$
f (x) = \frac {\pi}{4} - (\frac {2}{\pi} \cos x - \sin x) - \frac {1}{2} \sin 2 x - (\frac {2}{9 \pi} \cos 3 x - \frac {1}{3} \sin 3 x) \dots
$$

在 $x = \pm \pi$ 时，上式右边收敛于

$$
\frac {f (\pi - 0) + f (- \pi - 0)}{2} = \frac {\pi + 0}{2} = \frac {\pi}{2}.
$$

于是，在 $[- \pi, \pi]$ 上 $f$ 的傅里叶级数的图像如图15-4所示（注意它与图15-3的差别）.

![](images/f88856a2c59d80a0a6e904833feab1a70d8cfcd0edaa1a6b86d8531cb38b0004.jpg)

<details>
<summary>line</summary>

| x       | y = f(x) |
| ------- | -------- |
| -3π     | 0        |
| -2π     | π/2      |
| -π      | π        |
| 0       | 0        |
| π       | π/2      |
| 2π      | π        |
| 3π      | 0        |
| 4π      | π/2      |
| 5π      | 0        |
</details>

图15-4

# 例 (2)

将下列函数展开成傅里叶级数:

$$
f (x) = \left\{ \begin{array}{l l} x ^ {2}, & 0 <   x <   \pi \\ 0, & x = \pi \\ - x ^ {2}, & \pi <   x \leq 2 \pi \end{array} \right.
$$

解 $f$ 及其周期延拓的图形如图15-5所示. 显然 $f$ 是按段光滑的, 因此可以展开成傅里叶级数.

![](images/d8d3a9f236d30b6dd4c3cc2bd2d7c4842ee4544e0e00d5dc3f6a77f4f16def2b.jpg)

<details>
<summary>text_image</summary>

y
y = f(x)
-3π -2π -π O π 2π 3π x
x
</details>

图15-5

在 $[0,2\pi]$ 上计算傅里叶级数如下：

$$
\begin{array}{l} a _ {0} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \mathrm{d} x = \frac {1}{\pi} \int_ {0} ^ {\pi} x ^ {2} \mathrm{d} x + \frac {1}{\pi} \int_ {\pi} ^ {2 \pi} (- x ^ {2}) \mathrm{d} x \\ = \frac {\pi^ {2}}{3} - \frac {7 \pi^ {2}}{3} = - 2 \pi^ {2} \\ a _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \cos n x d x \\ = \frac {1}{\pi} \int_ {0} ^ {\pi} x ^ {2} \cos n x \mathrm{d} x + \frac {1}{\pi} \int_ {\pi} ^ {2 \pi} (- x ^ {2}) \cos n x \mathrm{d} x \\ = \left. \frac {1}{\pi} \left[ \left(\frac {x ^ {2}}{n} - \frac {2}{n ^ {3}}\right) \sin n x + \frac {2 x}{n ^ {2}} \cos n x \right] \right| _ {0} ^ {\pi} \\ - \left. \frac {1}{\pi} \left[ \left(\frac {x ^ {2}}{n} - \frac {2}{n ^ {3}}\right) \sin n x + \frac {2 x}{n ^ {2}} \cos n x \right] \right| _ {\pi} ^ {2 \pi} \\ = \frac {4}{n ^ {2}} \left[ (- 1) ^ {n} - 1 \right], \\ \end{array}
$$

$$
\begin{array}{l} b _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} f (x) \sin n x d x \\ = \frac {1}{\pi} \int_ {0} ^ {\pi} x ^ {2} \sin n x d x + \frac {1}{\pi} \int_ {\pi} ^ {2 \pi} (- x ^ {2}) \sin n x d x \\ = \left. \frac {1}{\pi} \left[ \left(- \frac {x ^ {2}}{n} + \frac {2}{n ^ {3}}\right) \cos n x + \frac {2 x}{n ^ {2}} \sin n x \right] \right| _ {0} ^ {\pi} \\ - \left. \frac {1}{\pi} \left[ \left(- \frac {x ^ {2}}{n} + \frac {2}{n ^ {3}}\right) \cos n x + \frac {2 x}{n ^ {2}} \sin n x \right] \right| _ {\pi} ^ {2 \pi} \\ = \frac {2}{\pi} \left\{\frac {\pi^ {2}}{n} + \left(\frac {\pi^ {2}}{n} - \frac {2}{n ^ {3}}\right) [ 1 - (- 1) ^ {n} ] \right\}. \\ \end{array}
$$

所以当 $x \in (0, \pi) \cup (\pi, 2\pi)$ 时，

$$
\begin{array}{l} f (x) = - \pi^ {2} + \sum_ {n = 1} ^ {\infty} \left\{\frac {4}{n ^ {2}} [ (- 1) ^ {n} - 1 ] \cos n x + \frac {2}{\pi} \left[ \frac {\pi^ {2}}{n} + \left(\frac {\pi^ {2}}{n} - \frac {2}{n ^ {3}}\right) (1 - (- 1) ^ {n}) \right] \sin n x \right\} \\ = - \pi^ {2} - 8 \left(\cos x + \frac {1}{3 ^ {2}} \cos 3 x + \frac {1}{5 ^ {2}} \cos 5 x + \dots\right) \\ + \frac {2}{\pi} \left\{\left(3 \pi^ {2} - 4\right) \sin x + \frac {\pi^ {2}}{2} \sin 2 x + \left(\frac {3 \pi^ {2}}{3} - \frac {4}{3 ^ {3}}\right) \sin 3 x + \frac {\pi^ {2}}{4} \sin 4 x + \dots \right\}. \\ \end{array}
$$

当 $x = \pi$ 时，由于 $\frac{f(\pi - 0) + f(\pi + 0)}{2} = 0$ ，所以

$$
0 = - \pi^ {2} + 8 \left(\frac {1}{1 ^ {2}} + \frac {1}{3 ^ {2}} + \frac {1}{5 ^ {2}} + \dots\right) \tag {14}
$$

当 $x = 0$ 或 $2\pi$ 时，由于

$$
\frac {1}{2} (f (0 - 0) + f (0 + 0)) = \frac {1}{2} \left(- 4 \pi^ {2} + 0\right) = - 2 \pi^ {2},
$$

因此

$$
- 2 \pi^ {2} = - \pi^ {2} - 8 \left(\frac {1}{1 ^ {2}} + \frac {1}{3 ^ {2}} + \frac {1}{5 ^ {2}} + \dots\right). \tag {15}
$$

由 (14) 或 (15) 都可推得 $\frac{1}{1^{2}} + \frac{1}{3^{2}} + \frac{1}{5^{2}} + \cdots = \frac{\pi^{2}}{8}$ .

注 上式提供了一个计算 $\pi$ 的方法. 还可以找出其他展开式来计算 $\pi$ , 关键是收敛速度要快.

# 例 (3)

在电子技术中经常用到矩形波（如图15-6所示），反映的是一种复杂的周期运动，用傅里叶级数展开后，就可以将复杂的矩形波看成一系列不同频率的简谐振动的叠加，在电工学中称为谐波分析.

设 $f(x)$ 是周期为 $2\pi$ 的矩形波函数（图15-6），在 $[- \pi, \pi)$ 上的表达式为

$$
f (x) = \left\{ \begin{array}{c c} - \frac {\pi}{4}, & - \pi \leq x <   0, \\ 0 & x = 0 \\ \frac {\pi}{4}, & 0 <   x <   \pi . \end{array} \right.
$$

![](images/a31de41030c201d7863503eb4090afc465fbed832c35c2e35c36915cbc6cb556.jpg)

<details>
<summary>text_image</summary>

y
π/4
-π
O
π
x
-π/4
</details>

求该矩形波函数的傅里叶展开式.

解 由于 $f(x)$ 是奇函数, 积分区间是对称区间 $[- \pi, \pi]$ , 所以

$$
a _ {0} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \mathrm{d} x = 0,
$$

$$
a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \cos n x \mathrm{d} x = 0,
$$

$$
b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x) \sin n x \mathrm{d} x \stackrel {\text {偶}} {=} \frac {2}{\pi} \int_ {0} ^ {\pi} \frac {\pi}{4} \sin n x \mathrm{d} x
$$

$$
= \left. \frac {1}{2} \cdot \frac {1}{n} \cos n x \right| _ {\pi} ^ {0} = \frac {1}{2 n} (1 - \cos n \pi) = \left\{ \begin{array}{l l} \frac {1}{n}, n = 1, 3, 5, \dots , \\ 0, n = 2, 4, 6, \dots . \end{array} \right.
$$

于是，

当 $x \neq k\pi, k = 0, \pm1, \pm2, \cdots$ 时， $f(x) = \sin x + \frac{1}{3} \sin 3x + \cdots + \frac{1}{2n-1} \sin(2n-1)x + \cdots$ .

$x = k\pi, k = 0, \pm 1, \pm 2, \cdots$ 时，级数收敛到 0 (实际上级数每一项都为 0).

![](images/2440f1e5e43736308eba269d258bbeab2dbc95a313e1323e4b68b80a3fef0b01.jpg)

<details>
<summary>text_image</summary>

n = 7
n = 2
π/4
n = 1
-π
O
π
x
-π/4
图 15 - 7
</details>

# 复习思考题

设函数 $f$ 在 $[- \pi, \pi]$ 上可积，并且 $f(-\pi) \neq f(\pi)$ ，这样的函数能否求出其傅里叶级数？

作业

p.80 1 单、2、3 单

# 数学分析

2025-2026 (2)

Ch. 15b

# 沈超敏

# 计算机科学与技术学院

# 回顾：3 个重要级数

$$
1 - \frac {1}{2} + \dots + (- 1) ^ {n - 1} \frac {1}{n} + \dots
$$

伯努利的努力，对数函数，神奇的级数表达

11.6万 279 2024-11-03 10:07:25 未经作者授权，禁止转载

$$
\begin{aligned}
& \int \frac{1}{1 + x} \mathrm{d}x = \int (1 - x + x^2 - x^3 + x^4 \cdots) \mathrm{d}x \\
& \qquad = \int 1 \mathrm{d}x - \int x \mathrm{d}x + \int x^2 \mathrm{d}x - \int x^3 \mathrm{d}x \cdots \\
& \qquad = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} \cdots \\
& \qquad = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} \cdots
\end{aligned}
$$

![](images/ce22ec9c7d81548cfd61bb8741727d3f206f4d68a019b3bfc61209d0cbc6b10a.jpg)

科技3D视界 发消息

科技的底层逻辑，用动画来讲解就很直观

充电

\+ 关注 52.2万

弹幕列表

【喂饭教程】搭建企业级知识库问答系统，本地、免费、...

大模型-先知

本地、免费、私有化、离线

正说微积分 (18/34)

自动连播

856.9万播放 @简介

订阅合集

不定积分与定积分，那些颜来倒去的关系

06:11

Ⅲ伯努利的努力，对数函数，神奇的级数

06:30

微积分的开端，牛顿二项式定理

07:38

换元积分法，神奇的坐标变换

05:39

函数相乘的几何意义，分部积分法

05:03

相对旋转，数不明白的圈圈，以及优雅的摆线

06:36

数字可以设计吗？什么是非标准的微积分？

06:20

![](images/139f1d5a9131bff5facb852fbdc85e02a39bb1f0955a4f67d549f073a6491d72.jpg)

最具传奇色彩的一次求导运算，欧拉数，到底怎么来的？

科技3D视界

33.0万 444

![](images/9bf1450ca665f194e193085160de6078737ee76a2e90c4a1c1838b369a543629.jpg)

欧拉的神作，伽玛函数，以及哥德巴赫猜想

科技3D视界

72.6万 785

![](images/59eaa611b754dd7fcc2a8704c2c9ac1f989921cd21fb1dc4b8772438bf713a17.jpg)

以欧拉之名，回看e之缘起

科技3D视界

34.5万 480

![](images/64194c4802137c27c464c744a5331d81ec3d5be74df675fc2f47b502bd8d6f15.jpg)

高斯的执念，细思极恐的低维空间，以及微分几何的递起.

# 贝塞尔问题

![](images/ca44e02f48065380a1d749e25493f6e650dfce3b29630b900d68b68f2580e66c.jpg)

<details>
<summary>text_image</summary>

1 + \frac{1}{4} + \frac{1}{9} + \frac{1}{16} + \frac{1}{25} + \cdots + \frac{1}{k^2} + \cdots
\{x_1 \cdot x^2, x_2 \in [n, n]} 
V_{A}(n, n) x^2 \cdot \frac{1}{3} + k^2 \cos^2 \frac{1}{n} G(x,y)
x\text{平方等于三分之派的平方}
</details>

$$
\begin{array}{rl}&{a_{n}=\frac{1}{\pi}\int_{0}^{\pi}x^{2}\sin nxdx=\left(-1\right)^{n}\frac{4}{n^{2}}}\\&{\quad-\frac{1}{n}\int_{0}^{\pi}x^{2}d\sin x=\frac{1}{n}\left[1^{2}\sin nx\Big|_{0}^{\pi}-\int_{0}^{\pi}2x\sin nx dx\right]}\\&{\quad=-\frac{2}{n}\int_{0}^{\pi}x^{2}\sin nx dx}\\&{\quad=\frac{1}{n^{2}}\int_{0}^{\pi}x d\cos nx}\\&{\quad=\frac{3}{n^{2}}\left[1^{2}\cos nx\Big|_{0}^{\pi}-\int_{0}^{\pi} \cos nx dx\right]}\\&{\quad=C-1)^{n}\frac{2\pi}{n^{2}}}\end{array}
$$

# 第十五章 傅里叶级数 §2 以 $2l$ 为周期的函数的展开式

① 以 $2l$ 为周期的函数的傅里叶级数  
② 偶函数与奇函数的傅里叶级数

上节讨论了以 $2\pi$ 为周期，或定义在 $(- \pi, \pi]$ 上然后作 $2\pi$ 周期廷拓的函数的傅里叶展开式，本节讨论更有一般性的以 $2l$ 为周期的函数的傅里叶展开式，以及偶函数和奇函数的傅里叶展开式.

# 以 2l 为周期的函数的傅里叶级数

设 $f(x)$ 是以 2l 为周期的函数, 通过变量替换:

$$
\frac {\pi x}{l} = t \text {或} x = \frac {l t}{\pi}
$$

就可以将 f 变换成以 $2\pi$ 为周期的关于变量 t 的函数 $f\left(\frac{lt}{\pi}\right)$ ，记为 $F(t)$ .

若 $f$ 在 $[-l, l]$ 上可积，则 $F$ 在 $[- \pi, \pi]$ 上也可积，这时函数 $F$ 的傅里叶级数展开式是：

$$
F (t) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n t + b _ {n} \sin n t\right) \tag {1}
$$

其中

$$
a _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} F (t) \cos n t \mathrm{d} t, \quad n = 1, 2, \dots \tag {2}
$$

$$
b _ {n} = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} F (t) \sin n t d t, \quad n = 1, 2, \dots .
$$

因为 $t = \frac{\pi x}{l}$ ，所以 $F(t) = f\left(\frac{lt}{\pi}\right) = f(x)$ . 于是由 (1) 与 (2) 式分别得

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos \frac {n \pi x}{l} + b _ {n} \sin \frac {n \pi x}{l}\right) \tag {3}
$$

$$
a _ {n} = \frac {1}{\pi} \int_ {t = - \pi} ^ {\pi} f (x) \cos n t d t = \frac {1}{\pi} \int_ {x = - l} ^ {l} f (x) \cos \frac {n \pi x}{l} \mathrm{d} \frac {\pi x}{l} = \frac {1}{l} \int_ {- l} ^ {l} f (x) \cos \frac {n \pi x}{l} \mathrm{d} x, \tag {4}
$$

$$
b _ {n} = \frac {1}{l} \int_ {- l} ^ {l} f (x) \sin \frac {n \pi x}{l} \mathrm{d} x, \quad n = 1, 2, 3, \dots . \quad n = 0, 1, 2, \dots ,
$$

这里 (4) 式是以 $2l$ 为周期的函数 $f$ 的傅里叶系数, (3) 式是 $f$ 的傅里叶级数. 若函数 $f$ 在 $[-l, l]$ 上按段光滑, 则同样可由收敛定理知道

$$
\frac {f (x + 0) + f (x - 0)}{2} = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos \frac {n \pi x}{l} + b _ {n} \sin \frac {n \pi x}{l}\right). \tag {5}
$$

# 例

将函数

$$
f (x) = \left\{ \begin{array}{l l} 0, & - 5 \leq x <   0 \\ 3, & 0 \leq x <   5 \end{array} \right.
$$

展开成傅里叶级数.

解 由于 $f$ 在 $(-5,5]$ 上按段光滑，因此可以展开成傅里叶级数。根据(4)式，有

$$
a _ {0} = \frac {1}{5} \int_ {- 5} ^ {5} f (x) \mathrm{d} x = \frac {1}{5} \int_ {0} ^ {5} 3 \mathrm{d} x = 3,
$$

$$
a _ {n} = \frac {1}{5} \int_ {- 5} ^ {0} 0 \cdot \cos \frac {n \pi x}{5} \mathrm{d} x + \frac {1}{5} \int_ {0} ^ {5} 3 \cos \frac {n \pi x}{5} \mathrm{d} x
$$

$$
= \left. \frac {3}{5} \cdot \frac {5}{n \pi} \sin \frac {n \pi x}{5} \right| _ {0} ^ {5} = 0, \quad n = 1, 2, \dots ,
$$

$$
b _ {n} = \frac {1}{5} \int_ {0} ^ {5} 3 \sin \frac {n \pi x}{5} \mathrm{d} x
$$

$$
= \left. \frac {3}{5} \left[ - \frac {5}{n \pi} \cos \frac {n \pi x}{5} \right] \right| _ {0} ^ {5} = \frac {3 (1 - \cos n \pi)}{n \pi}
$$

$$
= \left\{ \begin{array}{l l} \frac {6}{(2 k - 1) \pi}, & n = 2 k - 1, k = 1, 2, \dots , \\ 0, & n = 2 k, 2 k = 1, 2, \dots \end{array} \right.
$$

代入 (5) 式,

$$
\frac {f (x + 0) + f (x - 0)}{2} = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos \frac {n \pi x}{l} + b _ {n} \sin \frac {n \pi x}{l}\right). \tag {5}
$$

得

$$
f (x) = \frac {3}{2} + \sum_ {k = 1} ^ {\infty} \frac {6}{(2 k - 1) \pi} \sin \frac {(2 k - 1) \pi x}{5}
$$

$$
= \frac {3}{2} + \frac {6}{\pi} \left(\sin \frac {\pi x}{5} + \frac {1}{3} \sin \frac {3 \pi x}{5} + \frac {1}{5} \sin \frac {5 \pi x}{5} + \dots\right).
$$

这里 $x\in (-5,0)\cup (0,5)$ .当 $x = 0$ 和 $\pm 5$ 时级数收敛于 $\frac{3}{2}$

# 偶函数与奇函数的傅里叶级数

设 f 是以 2l 为周期的偶函数, 或是定义在 $[-l, l]$ 上的偶函数,

则在 $[-l, l]$ 上， $f(x) \cos nx$ 是偶函数， $f(x) \sin nx$ 是奇函数。因此， $f$ 的傅里叶系数（4）是

$$
\left. \begin{array}{l} a _ {n} = \frac {1}{l} \int_ {- l} ^ {l} f (x) \cos \frac {n \pi x}{l} \mathrm{d} x \\ = \frac {2}{l} \int_ {0} ^ {l} f (x) \cos \frac {n \pi x}{l} \mathrm{d} x, \quad n = 0, 1, 2, \dots , \\ b _ {n} = \frac {1}{l} \int_ {- l} ^ {l} f (x) \sin \frac {n \pi x}{l} \mathrm{d} x = 0, n = 1, 2, \dots \end{array} \right\} \tag {6}
$$

于是偶函数 $f$ 的傅里叶级数只含余弦函数的项，即

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} a _ {n} \cos \frac {n \pi x}{l}, \tag {7}
$$

其中 $a_{n}$ 如 (6) 式所示. (7) 式右边的级数称为余弦级数.

同理, 若 $f$ 是以 $2l$ 为周期的奇函数, 或是定义在 $[-l, l]$ 上的奇函数, 类似可得

$$
\left. \begin{array}{l} a _ {n} = \frac {1}{l} \int_ {- l} ^ {l} f (x) \cos \frac {n \pi x}{l} \mathrm{d} x = 0, n = 0, 1, 2, \dots \\ b _ {n} = \frac {2}{l} \int_ {0} ^ {l} f (x) \sin \frac {n \pi x}{l} \mathrm{d} x, \quad n = 1, 2, \dots \end{array} \right\} \tag {8}
$$

所以当 $f$ 是奇函数时，它的傅里叶级数只含有正弦函数的项，即

$$
f (x) \sim \sum_ {n = 1} ^ {\infty} b _ {n} \sin \frac {n \pi x}{l}, \tag {9}
$$

其中 $b_{n}$ 如 (8) 式所示. (9) 式右边的级数称为正弦级数.

当 $l = \pi$ 时，则偶函数 f 所展开成的余弦函数为

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} a _ {n} \cos n x, \tag {10}
$$

其中

$$
a _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \cos n x d x, \quad n = 0, 1, 2, \dots . \tag {11}
$$

当且 f 为奇函数时，则它展成的正弦级数为

$$
f (x) \sim \sum_ {n = 1} ^ {\infty} b _ {n} \sin n x, \tag {12}
$$

其中

$$
b _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \sin n x \mathrm{d} x, n = 1, 2, \dots \tag {13}
$$

注 如何将定义在 $[0, \pi]$ 上（或更一般地 $[0, l]$ 上）的函数展开成余弦级数或正弦级数？

1) 将定义在 $[0, \pi]$ 上的函数作偶式延拓或奇式延拓到 $[- \pi, \pi]$ 上（如图 15-8(a) 或 (b)).  
2) 求延拓后函数的傅里叶级数, 即得 (10) 或 (12) 形式.

![](images/42f9512117ac3780f179bb552180dd415afa0223a1327bfd4e8b75cb2e2a70a4.jpg)

<details>
<summary>text_image</summary>

-π
O
x
y
y
</details>

(a)偶式延拓

![](images/d729dfa13f219592eaa5849bff6f9da1ec8084deada4483fb8f4fa628f343fd4.jpg)

<details>
<summary>text_image</summary>

(b)奇式延拓
</details>

也可以不作延拓直接使用公式 (11) 或 (13), 计算出它的傅里叶系数, 得到余弦或正弦级数。

# 例 (2)

设函数

$$
f (x) = | \sin x |, - \pi \leq x <   \pi ,
$$

求 f 的傅里叶级数展开式.

解 $f$ 是 $[- \pi, \pi]$ 上的偶函数, 图15-9是这函数及其周期延拓的图形. 由于 $f$ 是图15-9按段光滑函数, 因此可以展开成傅里叶级数, 而且这个级数为余弦级数.

由 (10) 式 (这时可把其中 “\~” 改为 “=” ) 知道 $\left|\sin x\right|=\frac{a_{0}}{2}+\sum_{n=1}^{\infty}a_{n}\cos nx,$

$$
| \sin x | = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} a _ {n} \cos n x, \text {其中}
$$

$$
a _ {0} = \frac {2}{\pi} \int_ {0} ^ {\pi} \sin x d x = \frac {4}{\pi}, \quad a _ {1} = \frac {2}{\pi} \int_ {0} ^ {\pi} \sin x \cos x d x = 0,
$$

$$
a _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} | \sin x | \cos n x d x = \frac {2}{\pi} \int_ {0} ^ {\pi} \sin x \cos n x d x
$$

$$
= \frac {2}{\pi} \int_ {0} ^ {\pi} \frac {1}{2} [ \sin (1 - n) x + \sin (1 + n) x ] d x
$$

$$
= \frac {1}{\pi} \frac {2}{n ^ {2} - 1} [ \cos (n - 1) \pi - 1 ] \quad (n \neq 1)
$$

$$
= \left\{ \begin{array}{l l} 0, & n = 3, 5, \dots , \\ - \frac {4}{\pi} \frac {1}{n ^ {2} - 1}, & n = 2, 4, \dots . \end{array} \right..
$$

所以

$$
\begin{array}{l} | \sin x | = \frac {2}{\pi} - \frac {1}{\pi} \sum_ {m = 1} ^ {\infty} \frac {4}{4 m ^ {2} - 1} \cos 2 m x \\ = \frac {2}{\pi} \left[ 1 - 2 \sum_ {m = 1} ^ {\infty} \frac {\cos 2 m x}{4 m ^ {2} - 1} \right], - \infty <   x <   + \infty . \\ \end{array}
$$

当 $x = 0$ 时，有

$$
0 = \frac {2}{\pi} \left(1 - 2 \sum_ {m = 1} ^ {\infty} \frac {1}{4 m ^ {2} - 1}\right).
$$

由此可得

$$
\boxed {\frac {1}{2} = \frac {1}{1 \cdot 3} + \frac {1}{3 \cdot 5} + \dots + \frac {1}{(2 m - 1) (2 m + 1)} + \dots}
$$

例 (3)

求定义在 $[0, \pi]$ 上的函数

$$
f (x) = \left\{ \begin{array}{l l} 1, & 0 <   x <   h, \\ \frac {1}{2}, & x = h, \\ 0, & h <   x \leq \pi \end{array} \right.
$$

(其中 $0 < h < \pi$ ) 的正弦展开式.

![](images/93ac5d62ac0283d08b8a61e43ff2d60f13e7ca033eee025f589f7690488ecba5.jpg)

<details>
<summary>text_image</summary>

y
1
O h π x
</details>

解 函数 f 如图 15-10 所示, 它是按段光滑函数, 因而可以展开成正弦级数 (12), 其系数

$$
b _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \sin n x \mathrm{d} x = \frac {2}{\pi} \int_ {0} ^ {h} \sin n x \mathrm{d} x
$$

$$
= \left. \frac {2}{\pi} \left(\frac {- \cos n x}{n}\right) \right| _ {0} ^ {h} = \frac {2}{n \pi} (1 - \cos n h).
$$

所以

$$
f (x) = \frac {2}{\pi} \sum_ {n = 1} ^ {\infty} \frac {(1 - \cos n h)}{n} \sin n x, \quad 0 <   x <   h, h <   x <   \pi .
$$

当 x = 0 时, 级数的和为 0 ;

当 $x = h$ 时，有

$$
{\frac {2}{\pi}} \sum_ {n = 1} ^ {\infty} {\frac {(1 - \cos n h)}{n}} \sin n h = {\frac {1 + 0}{2}} = {\frac {1}{2}}.
$$

若令 $h = \pi$ ，则有

$$
\begin{array}{l} f (x) = \frac {2}{\pi} \sum_ {n = 1} ^ {\infty} \frac {1 - (- 1) ^ {n}}{n} \sin n x \\ = \frac {4}{\pi} \left(\sin x + \frac {1}{3} \sin 3 x + \frac {1}{5} \sin 5 x + \dots\right), 0 <   x <   \pi , \\ \end{array}
$$

且当 $x = 0, \pi$ 时，级数收敛于0.

# 例 (4)

把 $f(x)=x$ 在 $(0,2)$ 内展开成:

(i) 正弦级数; (ii) 余弦级数.

解 (i) 为了把 $f$ 展开为正弦级数, 对 $f$ 做奇式周期延拓, 并由奇函数系数公式 (8) 有

$$
a _ {n} = 0, \quad n = 0, 1, 2, \dots ,
$$

$$
b _ {n} = \frac {2}{2} \int_ {0} ^ {2} x \sin {\frac {n \pi x}{2}} \mathrm{d} x = - \frac {4}{n \pi} \cos n \pi
$$

$$
= \frac {4}{n \pi} (- 1) ^ {n + 1}, n = 1, 2, \dots .
$$

![](images/2dd0b78a4d5d401a4d6e0563c358a6b541d791726bb454fb64e5dbd25eb38964.jpg)

<details>
<summary>scatter</summary>

| x | y |
|---|---|
| -6 | -2 |
| -2 | -2 |
| 0 | -2 |
| 2 | -2 |
| 6 | -2 |
| 6 | -2 |
</details>

所以当 $x \in (0,2)$ 时，由(9)及收敛定理得到

$$
\begin{array}{l} f (x) = x = \sum_ {n = 1} ^ {\infty} \frac {4}{n \pi} (- 1) ^ {n + 1} \sin \frac {n \pi x}{2} \\ = \frac {4}{\pi} \left(\sin \frac {\pi x}{2} - \frac {1}{2} \sin \frac {2 \pi x}{2} + \frac {1}{3} \sin \frac {3 \pi x}{2} + \dots\right). \\ \end{array}
$$

但当 x = 0, 2 时，右边级数收敛于 0 .

(ii) 展开为余弦级数. 为了将 $f$ 展开成余弦级数, 对 $f$ 做偶式延拓 (图15-12). 由公式 (6) 得 $f$ 的傅里叶系数为

$$
b _ {n} = 0, \quad n = 1, 2, \dots , \quad a _ {0} = \int_ {0} ^ {2} x \mathrm{d} x = 2
$$

$$
a _ {n} = \frac {2}{2} \int_ {0} ^ {2} x \cos {\frac {n \pi x}{2}} \mathrm{d} x = \frac {4}{n ^ {2} \pi^ {2}} (\cos n \pi - 1)
$$

$$
= \frac {4}{n ^ {2} \pi^ {2}} \left[ (- 1) ^ {n} - 1 \right], \quad n = 1, 2, \dots
$$

或

$$
a _ {2 k - 1} = \frac {- 8}{(2 k - 1) ^ {2} \pi^ {2}}, \quad a _ {2 k} = 0 \quad (k = 1, 2, \dots).
$$

![](images/d62eb45923555c695e83bf79ca3473bd690074c63cb4b2d1e2fced1144843e56.jpg)

<details>
<summary>line</summary>

| x | y |
|---|---|
| -6 | -2 |
| -4 | -3 |
| -2 | -1 |
| 0 | 0 |
| 2 | -1 |
| 4 | -3 |
| 6 | -1 |
</details>

图15-12

所以当 $x \in (0,2)$ 时，由（7）及收敛定理得到

$$
\begin{array}{l} f (x) = x = 1 + \sum_ {k = 1} ^ {\infty} \frac {- 8}{(2 k - 1) ^ {2} \pi^ {2}} \cos \frac {(2 k - 1) \pi x}{2} \\ = 1 - \frac {8}{\pi^ {2}} \left(\cos \frac {\pi x}{2} - \frac {1}{3 ^ {2}} \cos \frac {3 \pi x}{2} + \frac {1}{5 ^ {2}} \cos \frac {5 \pi x}{2} + \dots\right). \end{array} \tag {15}
$$

由例4可以看到，同样一个函数在同样的区间上可以用正弦级数表示，也可以用余弦级数表示，甚至作适当延拓后，可以用更一般的形式(5)来表示.

# 作业

p.87 1 单、3

# 数学分析

# 2025-2026 (2)

# 沈超敏

# 计算机科学与技术学院

# Ch. 15C

- 结束本章  
- 幂级数和 Fourier 级数的习题

# 上次课后题目

所以

$$
4 \cos^ {3} x = \cos 3 x + 3 \cos x
$$

从而

$$
\boxed {\cos^ {3} x = \frac {3}{4} \cos x + \frac {1}{4} \cos 3 x}
$$

这就是它的 Fourier 展开。

如果按 Fourier 级数标准形式

$$
f (x) \sim \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right),
$$

那么对 $f(x) = \cos^3 x$

$$
a _ {1} = \frac {3}{4}, \quad a _ {3} = \frac {1}{4},
$$

其余 $a_{n} = 0$

并且

$$
a _ {0} = 0, \qquad b _ {n} = 0 \quad (\forall n).
$$

所以 Fourier 级数就是

$$
\cos^ {3} x = \frac {3}{4} \cos x + \frac {1}{4} \cos 3 x.
$$

# Fourier 级数的奇延拓、偶延拓在原始区间内是相同的

例： $f(x) = 1$ for $x\in (0,\pi)$

偶延拓后，在 $x \in (0, \pi)$ ， $f(x) = 1$ .

奇延拓后， $F(x)=\left\{\begin{aligned}1,&\quad0<x<\pi,\\ -1,&\quad-\pi<x<0\end{aligned}\right.$

该函数的正弦级数展开在 $(0, \pi)$ 为：

$$
F (x) = \frac {4}{\pi} \sum_ {k = 0} ^ {\infty} \frac {\sin ((2 k + 1) x)}{2 k + 1}
$$

![](images/9d97d1e516bcf4151efa5f357ede0d77d5440a431236b9b8c7f2db86919eca45.jpg)

<details>
<summary>line</summary>

| t    | u     |
| ---- | ----- |
| -3   | -0.5  |
| -2   | 0.0   |
| -1   | 0.0   |
| 0    | 1.0   |
| 1    | 1.0   |
| 2    | 1.0   |
| 3    | 0.0   |
</details>

$$
u (t) = \frac {4}{\pi} (\sin t + \frac {1}{3} \sin 3 t + \frac {1}{5} \sin 5 t + \frac {1}{7} \sin 7 t + \dots)
$$

# 第十五章 值里叶级数 值里叶级数收敛定理的证明

# 定理（预备定理 1 （贝塞尔（Bessel）不等式））

若函数 $f$ 在 $[- \pi, \pi]$ 上可积，则

$$
\frac {a _ {0} ^ {2}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \leq \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f ^ {2} (x) \mathrm{d} x. \tag {1}
$$

其中 $a_{n}, b_{n}$ 为 f 的傅里叶系数.

(1) 式称为贝塞尔不等式.

给出部分和 $S_{m}$ 的表达式

$$
\int_ {- \pi} ^ {\pi} S _ {m} ^ {2} d x = \frac {\pi a _ {0} ^ {2}}{2} + \pi \sum_ {n = 1} ^ {m} (a _ {n} ^ {2} + b _ {n} ^ {2}),
$$

然后利用 $\int_{-\pi}^{\pi}[f(x) - S_m(x)]^2\mathrm{d}x\geq 0$

# 证令

$$
S _ {m} (x) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {m} \left(a _ {n} \cos n x + b _ {n} \sin n x\right)
$$

考察积分

$$
\begin{array}{l} \int_ {- \pi} ^ {\pi} [ f (x) - S _ {m} (x) ] ^ {2} \mathrm{d} x \\ = \int_ {- \pi} ^ {\pi} f ^ {2} (x) \mathrm{d} x - 2 \int_ {- \pi} ^ {\pi} f (x) S _ {m} (x) \mathrm{d} x + \int_ {- \pi} ^ {\pi} S _ {m} ^ {2} (x) \mathrm{d} x. \tag {2} \\ \end{array}
$$

由于

$$
\int_ {- \pi} ^ {\pi} f (x) S _ {m} (x) \mathrm{d} x = \frac {a _ {0}}{2} \int_ {- \pi} ^ {\pi} f (x) \mathrm{d} x + \sum_ {n = 1} ^ {m} (a _ {n} \int_ {- \pi} ^ {\pi} f (x) \cos n x \mathrm{d} x + b _ {n} \int_ {- \pi} ^ {\pi} f (x) \sin n x \mathrm{d} x),
$$

所以

$$
\int_ {- \pi} ^ {\pi} f (x) S _ {m} (x) \mathrm{d} x = \frac {\pi}{2} a _ {0} ^ {2} + \pi \sum_ {n = 1} ^ {m} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right). \tag {3}
$$

对于 $S_{m}^{2}(x)$ 的积分. 应用三角函数的正交性, 有

$$
\begin{array}{l} \int_ {- \pi} ^ {\pi} S _ {m} ^ {2} (x) \mathrm{d} x = \int_ {- \pi} ^ {\pi} \left[ \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {m} \left(a _ {n} \cos n x + b _ {n} \sin n x\right) \right] ^ {2} \mathrm{d} x \\ = \left(\frac {a _ {0}}{2}\right) ^ {2} \int_ {- \pi} ^ {\pi} \mathrm{d} x + \sum_ {n = 1} ^ {m} \left[ a _ {n} ^ {2} \int_ {- \pi} ^ {\pi} \cos^ {2} n x \mathrm{d} x + b _ {n} ^ {2} \int_ {- \pi} ^ {\pi} \sin^ {2} n x \mathrm{d} x \right] \tag {4} \\ = \frac {\pi a _ {0} ^ {2}}{2} + \pi \sum_ {n = 1} ^ {m} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right). \\ \end{array}
$$

将 (3),(4) 代入 (2), 可得

$$
\begin{array}{l} 0 \leq \int_ {- \pi} ^ {\pi} [ f (x) - S _ {m} (x) ] ^ {2} \mathrm{d} x \\ = \int_ {- \pi} ^ {\pi} f ^ {2} (x) \mathrm{d} x - \frac {\pi a _ {0} ^ {2}}{2} - \pi \sum_ {n = 1} ^ {m} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right). \\ \end{array}
$$

因而 $\frac{a_0^2}{2} +\sum_{n = 1}^{m}\left(a_n^2 +b_n^2\right)\leq \frac{1}{\pi}\int_{-\pi}^{\pi}[f(x)]^2\mathrm{d}x,$ 对任何正整数 $m$ 成立．而 $\frac{1}{\pi}\int_{-\pi}^{\pi}[f(x)]^2\mathrm{d}x$ 为有限值，所以正项级数 $\frac{a_0^2}{2} +\sum_{n = 1}^{\infty}\left(a_n^2 +b_n^2\right)$ 的部分和数列有界，因而它收敛且不等式

$$
\frac {a _ {0} ^ {2}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \leq \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f ^ {2} (x) \mathrm{d} x. \tag {1}
$$

成立.

推论（1 黎曼-勒贝格定理）

若 $f$ 为可积函数，则

$$
\left.\begin{array}{l}\lim _ {n \rightarrow \infty} \int_ {- \pi} ^ {\pi} f (x) \cos n x \mathrm{d} x = 0,\\\lim _ {n \rightarrow \infty} \int_ {- \pi} ^ {\pi} f (x) \sin n x \mathrm{d} x = 0,\end{array}\right\} \tag {5}
$$

因为 (1) 的左边级数收敛, 所以当 $n \to \infty$ 时, 通项 $a_{n}^{2} + b_{n}^{2} \to 0$ , 亦即有 $a_{n} \to 0$ 与 $b_{n} \to 0$ .

因而 $\frac{a_0^2}{2} +\sum_{n = 1}^{m}\left(a_n^2 +b_n^2\right)\leq \frac{1}{\pi}\int_{-\pi}^{\pi}[f(x)]^2\mathrm{d}x,$ 对任何正整数 $m$ 成立．而 $\frac{1}{\pi}\int_{-\pi}^{\pi}[f(x)]^2\mathrm{d}x$ 为有限值，所以正项级数 $\frac{a_0^2}{2} +\sum_{n = 1}^{\infty}\left(a_n^2 +b_n^2\right)$ 的部分和数列有界，因而它收敛且不等式

$$
\frac {a _ {0} ^ {2}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} ^ {2} + b _ {n} ^ {2}\right) \leq \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f ^ {2} (x) \mathrm{d} x. \tag {1}
$$

成立.

# 推论 (1 黎曼-勒贝格定理)

若 $f$ 为可积函数，则

$$
\left.\begin{array}{l}\lim _ {n \rightarrow \infty} \int_ {- \pi} ^ {\pi} f (x) \cos n x \mathrm{d} x = 0,\\\lim _ {n \rightarrow \infty} \int_ {- \pi} ^ {\pi} f (x) \sin n x \mathrm{d} x = 0,\end{array}\right\} \tag {5}
$$

因为 (1) 的左边级数收敛, 所以当 $n \to \infty$ 时, 通项 $a_{n}^{2} + b_{n}^{2} \to 0$ , 亦即有 $a_{n} \to 0$ 与 $b_{n} \to 0$ .

# 推论 (2)

若 $f$ 为可积函数，则

$$
\left.\begin{array}{l}\lim _ {n \rightarrow \infty} \int_ {0} ^ {\pi} f (x) \sin \left(n + \frac {1}{2}\right) x \mathrm{d} x = 0\\\lim _ {n \rightarrow \infty} \int_ {- \pi} ^ {0} f (x) \sin \left(n + \frac {1}{2}\right) x \mathrm{d} x = 0\end{array}\right\} \tag {6}
$$

证 1) 由于

$$
\sin \left(n + \frac {1}{2}\right) x = \cos \frac {x}{2} \sin n x + \sin \frac {x}{2} \cos n x
$$

所以

$$
\begin{array}{l} \int_ {0} ^ {\pi} f (x) \sin \left(n + \frac {1}{2}\right) x d x \\ = \int_ {0} ^ {\pi} \left[ f (x) \cos \frac {x}{2} \right] \sin n x d x + \int_ {0} ^ {\pi} \left[ f (x) \sin \frac {x}{2} \right] \cos n x d x \\ = \int_ {- \pi} ^ {\pi} F _ {1} (x) \sin n x \mathrm{d} x + \int_ {- \pi} ^ {\pi} F _ {2} (x) \cos n x \mathrm{d} x \tag {7} \\ \end{array}
$$

其中

$$
F _ {1} (x) = \left\{ \begin{array}{l l} f (x) \cos \frac {x}{2}, & 0 \leq x \leq \pi , \\ 0, & - \pi \leq x <   0, \end{array} \right.
$$

$$
F _ {2} (x) = \left\{ \begin{array}{l l} f (x) \sin \frac {x}{2}, & 0 \leq x \leq \pi , \\ 0, & - \pi \leq x <   0. \end{array} \right.
$$

显见 $F_{1}$ 与 $F_{2}$ 和 $f$ 一样在 $[- \pi, \pi]$ 上可积. 由推论1,(7)式右端两项积分的极限在 $n \to \infty$ 时都等于零. 所以左边的极限为零.

2) 同样可以证明

$$
\lim _ {n \rightarrow \infty} \int_ {- \pi} ^ {0} f (x) \sin \left(n + \frac {1}{2}\right) x d x = 0
$$

# 定理 (预备定理 2)

若 $f$ 是以 $2\pi$ 为周期的函数，且在 $[- \pi, \pi]$ 上可积，则它的傅里叶级数的部分和 $S_{n}(x)$ 可写成

$$
S _ {n} (x) = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x + t) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} \mathrm{d} t, \tag {8}
$$

当 t = 0 时，被积函数中的不定式由极限

$$
\lim _ {t \to 0} \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} = n + \frac {1}{2}
$$

确定.

# 证 在傅里叶级数部分和

$$
S _ {n} (x) = \frac {a _ {0}}{2} + \sum_ {k = 1} ^ {n} \left(a _ {k} \cos k x + b _ {k} \sin k x\right)
$$

中，用傅里叶系数公式代入，可得

$$
\begin{array}{l} S _ {n} (x) = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} f (u) \mathrm{d} u + \frac {1}{\pi} \sum_ {k = 1} ^ {n} \left[ \left(\int_ {- \pi} ^ {\pi} f (u) \cos k u \mathrm{d} u\right) \cos k x \right. \\ \left. + \left(\int_ {- \pi} ^ {\pi} f (u) \sin k u \mathrm{d} u\right) \sin k x \right] \\ = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (u) \left[ \frac {1}{2} + \sum_ {k = 1} ^ {n} (\cos k u \cos k x + \sin k u \sin k x) \right] d u \\ = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (u) \left[ \frac {1}{2} + \sum_ {k = 1} ^ {n} \cos k (u - x) \right] d u. \\ \end{array}
$$

令 $u = x + t$ ，得

$$
S _ {n} (x) = \frac {1}{\pi} \int_ {- \pi - x} ^ {\pi - x} f (x + t) \left[ \frac {1}{2} + \sum_ {k = 1} ^ {n} \cos k t \right] \mathrm{d} t.
$$

由上面这个积分看到, 被积函数是周期为 $2\pi$ 的函数, 因此在 $[- \pi - x, \pi - x]$ 上的积分等于 $[- \pi, \pi]$ 上的积分, 再由第十二章 §3 的 (21) 式, 即

$$
\frac {1}{2} + \sum_ {k = 1} ^ {n} \cos k t = \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} \tag {9}
$$

![](images/fb37fade59dc7deaa7425299aeeae3591930b09793d645447666c08f9df0953d.jpg)

# 定理 (15.3 收敛定理)

若以 $2\pi$ 为周期的函数 $f$ 在 $[- \pi, \pi]$ 上按段光滑，则在每一点 $x \in [-\pi, \pi]$ ， $f$ 的傅里叶级数收敛于 $f$ 在点 $x$ 的左、右极限的算术平均值，即

$$
{\frac {f (x + 0) + f (x - 0)}{2}} = {\frac {a _ {0}}{2}} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \cos n x + b _ {n} \sin n x\right),
$$

其中 $a_{n}, b_{n}$ 为 f 的傅里叶系数.

证 只要证明在每一点 x 处, 下述极限成立:

$$
\lim _ {n \to \infty} \left[ \frac {f (x + 0) + f (x - 0)}{2} - S _ {n} (x) \right] = 0,
$$

即

$$
\lim _ {n \to \infty} \left[ \frac {f (x + 0) + f (x - 0)}{2} - \frac {1}{\pi} \int_ {- \pi} ^ {\pi} f (x + t) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} d t \right] = 0.
$$

或证明同时有

$$
\lim _ {n \rightarrow \infty} \left[ \frac {f (x + 0)}{2} - \frac {1}{\pi} \int_ {0} ^ {\pi} f (x + t) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} \mathrm{d} t \right] = 0, \tag {10}
$$

$$
\lim _ {n \rightarrow \infty} \left[ \frac {f (x - 0)}{2} - \frac {1}{\pi} \int_ {- \pi} ^ {0} f (x + t) \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} \mathrm{d} t \right] = 0. \tag {11}
$$

先证明 (10) 式. 对 (9) 式积分后得到

$$
\frac {1}{\pi} \int_ {- \pi} ^ {\pi} \frac {\sin \left(n + \frac {1}{2}\right) x}{2 \sin \frac {x}{2}} \mathrm{d} x = \frac {1}{\pi} \int_ {- \pi} ^ {\pi} \left(\frac {1}{2} + \sum_ {k = 1} ^ {n} \cos k x\right) \mathrm{d} x = 1,
$$

由于上式左边为偶函数, 因此两边乘以 $f(x+0)$ 后又得到

$$
{\frac {f (x + 0)}{2}} = {\frac {1}{\pi}} \int_ {0} ^ {\pi} f (x + 0) {\frac {\sin \left(n + {\frac {1}{2}}\right) t}{2 \sin {\frac {t}{2}}}} \mathrm{d} t.
$$

从而 (10) 式可改写为

$$
\lim _ {n \rightarrow \infty} \frac {1}{\pi} \int_ {0} ^ {\pi} [ f (x + 0) - f (x + t) ] \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} \mathrm{d} t = 0 \tag {12}
$$

令 $\varphi (t) = -\frac{f(x + t) - f(x + 0)}{2\sin\frac{t}{2}} = -\left[\frac{f(x + t) - f(x + 0)}{t}\right]\frac{\frac{t}{2}}{\sin\frac{t}{2}},\quad t\in (0,\pi ]$ .由此得到

$$
\lim _ {t \to 0 ^ {+}} \varphi (t) = - f ^ {\prime} (x + 0) \cdot 1 = - f ^ {\prime} (x + 0).
$$

再令 $\varphi(0) = -f'(x + 0)$ ，则函数 $\varphi$ 在点 t = 0 右连续.

因为 $\varphi$ 在 $[0,\pi]$ 上至多只有有限个第一类间断点,

所以 $\varphi$ 在 $[0,\pi]$ 上可积. 根据预备定理 1 和推论 2,

$$
\lim _ {n \rightarrow \infty} \frac {1}{\pi} \int_ {0} ^ {\pi} [ f (x + 0) - f (x + t) ] \frac {\sin \left(n + \frac {1}{2}\right) t}{2 \sin \frac {t}{2}} d t
$$

$$
= \lim _ {n \rightarrow \infty} \frac {1}{\pi} \int_ {0} ^ {\pi} \varphi (t) \sin \left(n + \frac {1}{2}\right) t d t = 0.
$$

这就证得 (12) 式成立, 从而 (10) 式成立. 用同样方法可证 (11) 也成立. 定理证毕.

![](images/af36b0be0245fc8830e3a8a1b7b7fc323c7a3145792792d3bd1258920494bfe3.jpg)

# 历年试题

# 一、(20 分) 填空题

1、幂级数 $\sum_{n=1}^{\infty}(-1)^{n}\frac{x^{n}}{2^{n}+3^{n}}$ 的收敛域是 \_\_\_\_ $(-3,3)$ 。

2、设 $z = e^{\sin(x+y)}$ ，则 $\frac{\partial^{2}z}{\partial y\partial x} = \frac{e^{\sin(x+y)}[\cos^{2}(x+y) - \sin(x+y)]}{\sqrt{x}}$   
3、 $f(x)=\ln(x+1)$ 在 x=1 处的泰勒展开式是

$$
f (x) = \quad \ln 2 + \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n - 1}}{n \cdot 2 ^ {n}} (x - 1) ^ {n} \quad (- 1 <   x \leq 3) \quad 。
$$

# 历年试题

2、若正项级数 $\sum_{n=1}^{\infty}a_{n}$ 收敛，则三角级数 $\sum_{n=1}^{\infty}a_{n}\sin nx$ （ B）。

A. 发散  
C. 和函数存在不连续

B. 和函数连续  
D. 和函数无界

# 历年试题

4、（8分）求幂级数 $\sum_{n = 1}^{\infty}(n + 2)x^{n + 3}$ 的收敛域及其和函数。

解： $\lim_{n\to +\infty}\frac{n + 3}{n + 2} = 1$ 收敛半径 $R = 1$

当 $x = \pm 1$ 时， $\lim_{n\to +\infty}(n + 2)x^{n + 3}\neq 0,$ 则 $\sum_{n = 1}^{\infty}(n + 2)x^{n + 3}$ 发散，故收敛域为 $(-1,1)$ 设

$$
s (x) = \sum_ {n = 1} ^ {\infty} (n + 2) x ^ {n + 3} \quad (| x | <   1)
$$

令 $g(x) = \sum_{n=1}^{\infty}(n+2)x^{n+1}\quad (|x| < 1)$ , 则 $s(x) = x^2 g(x)$ .

$$
\int_ {0} ^ {t} g (x) d x = \sum_ {n = 1} ^ {\infty} \int_ {0} ^ {t} (n + 2) x ^ {n + 1} d x = \sum_ {n = 1} ^ {\infty} t ^ {n + 2} = \frac {t ^ {3}}{1 - t}
$$

于是 $g(x) = \left(\frac{x^3}{1 - x}\right)' = \frac{3x^2 - 2x^3}{(1 - x)^2}$ （ $|x| < 1$ ）从而 $S(x) = \frac{3x^4 - 2x^5}{(1 - x)^2}$ （ $|x| < 1$ ）

# 5、（7 分）将函数

$$
f (x) = \left\{ \begin{array}{l l} 1, & 0 \leq x \leq 2 \\ 0, & 2 <   x \leq \pi \end{array} \right.
$$

展开为余弦级数。

解：做偶延拓

$$
b _ {n} = 0, \quad n = 1, 2 \dots
$$

$$
a _ {0} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) d x = \frac {2}{\pi} \left[ \int_ {0} ^ {2} 1 d x + \int_ {2} ^ {\pi} 0 d x \right] = \frac {4}{\pi}
$$

当 $n \geq 1$ 时，

$$
a _ {n} = \frac {2}{\pi} \int_ {0} ^ {\pi} f (x) \cos n x d x = \frac {2}{\pi} \int_ {0} ^ {\pi} \cos n x d x = \frac {2}{n \pi} \sin n x | _ {0} ^ {2} = \frac {2 \sin 2 n}{n \pi}
$$

![](images/deb92521f9eea13fc3729470de577591d16583c7d1b6fc8de97bf189e26d6760.jpg)

于是

$$
\frac {2}{\pi} + \sum_ {n = 1} ^ {\infty} \frac {2 \sin 2 n}{n \pi} \cos n x = \left\{ \begin{array}{l l} f (x) & x \in (- 2, 2) \cup (2, \pi ] \cup [ - \pi , - 2) \\ \frac {1}{2} & x = 2, - 2 \end{array} \right.
$$

其中， $f(x)$ 在 $[\pi,-2)\cup(-2,2)\cup(2,\pi]$ 上连续，光滑.且

$$
\begin{array}{l} f (- 2 - 0) = 0 \quad f (- 2 + 0) = 1 \\ f (2 - 0) = 1 \quad f (2 + 0) = 0 \\ \end{array}
$$

所以，在 $x \in [0, \pi] \setminus \{2\}$ 时，

$$
f (x) = \frac {2}{\pi} + \sum_ {n = 1} ^ {\infty} \frac {2 \sin 2 n}{n \pi} \cos n x
$$

x = -2 时，

$$
f (x) = 1 / 2.
$$

# 数学分析

2025-2026 (2)

Ch. 16a

# 沈超敏

# 计算机科学与技术学院

# 第十六章 多元函数的极限与连续

多元函数是一元函数的推广，它保留着一元函数的许多性质，同时又因自变量的增多而产生了许多新的性质.

下面着重讨论二元函数，由二元函数可以方便地推广到一般的多元函数中去。

# §1 平面点集与多元函数

# 一、平面点集

邻域、空心邻域、内点、外点、界点、聚点、导集、闭包、孤立点、开集、闭集、开域、闭域、区域、有界点集

# 二、 $\mathbb{R}^2$ 上的完备性定理

# 三、二元函数

# 四、n 元函数

# 平面点集

# 1. 平面点集的一些基本概念

由于二元函数的定义域是坐标平面上的点集，因此在讨论二元函数之前，有必要先了解平面点集的一些基本概念.

在平面上确立了直角坐标系之后，所有有序实数对 $(x, y)$ 与平面上所有点之间建立起了一一对应，坐标平面上满足某种条件 $P$ 的点的集合，称为平面点集，记作

$$
E = \{(x, y) | (x, y) \text {满足条件} P \}.
$$

(i) 全平面:

$$
\mathbb {R} ^ {2} = \{(x, y) \mid - \infty <   x <   + \infty , - \infty <   y <   + \infty \}. \tag {1}
$$

(ii) 圆:

$$
C = \left\{(x, y) \mid x ^ {2} + y ^ {2} <   r ^ {2} \right\}. \tag {2}
$$

(iii) 矩形:

$$
S = \{(x, y) \mid a \leq x \leq b, c \leq y \leq d \}, \tag {3}
$$

也常记作: $S = [a, b] \times [c, d]$ .

(iv) 点 $A(x_{0}, y_{0})$ 的 $\delta$ 邻域:

$$
\left\{(x, y) \mid (x - x _ {0}) ^ {2} + (y - y _ {0}) ^ {2} <   \delta^ {2} \right\} (\text {圆形})
$$

与 $\{(x,y)\mid|x-x_{0}|<\delta,|y-y_{0}|<\delta\}$ (方形).

![](images/dc9bacea6ea4486d0568662cf475b1071a95619e118fbf73ea9363ef31d3ac65.jpg)

<details>
<summary>text_image</summary>

y
C
O
r x
</details>

(a) 圆 $C$

![](images/5d16c3d5b4e2e4f413a89389445b3f9d0a49cbc65a12d496ba582f188f15e9e3.jpg)

<details>
<summary>text_image</summary>

y
d
S
O a b x
c
</details>

(b) 矩形
S

![](images/284918fcd5573503c40c200930532525921034600d461edc7ca8e6286dcd714c.jpg)

<details>
<summary>text_image</summary>

y
A
δ
O
x
</details>

(a) 圆邻域

![](images/bcfe5178e2ed9926213a856630b1e38a4b8fbf8d79916f5665af1f65b97b1d66.jpg)

<details>
<summary>text_image</summary>

y
A
δ
O
x
</details>

(b) 方邻域

由于点 A 的任意圆邻域可以包含在点 A 的某一方邻域之内 (反之亦然), 因此通常用 “点 A 的 $\delta$ 邻域” 或 “点 A 的邻域” 泛指这两种形状的邻域, 并用记号 $U(A; \delta)$ 或 $U(A)$ 来表示.

点 A 的空心邻域是指:

$$
\left\{(x, y) \mid 0 <   (x - x _ {0}) ^ {2} + (y - y _ {0}) ^ {2} <   \delta^ {2} \right\} (\text {圆})
$$

或

$$
\{(x, y) | \quad | x - x _ {0} | <   \delta , | y - y _ {0} | <   \delta , (x, y) \neq (x _ {0}, y _ {0}) \} (\text {方}),
$$

并用记号 $U^{\circ}(A;\delta)$ （或 $U^{\circ}(A)$ ）来表示.

注意: 不要把上面的空心方邻域错写成: (请指出错在何处?)

$$
\{(x, y) | \quad 0 <   | x - x _ {0} | <   \delta , 0 <   | y - y _ {0} | <   \delta \}.
$$

# 2. 点和点集之间的关系

(i) 内点 - 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点; 由 $E$ 的全体内点所构成的集合称为 $E$ 的内部, 记作 int $E$ .

(ii) 外点 - 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点; 由 $E$ 的全体外点所构成的集合称为 $E$ 的外部.

(iii) 界点 - 若 $\forall\delta > 0$ , 恒有

$$
U (A; \delta) \cap E \neq \varnothing \text {且} U (A; \delta) \cap E ^ {\mathrm{c}} \neq \varnothing
$$

(其中 $E^{c} = R^{2} \backslash E$ )，则称点 A 是 E 的界点；由 E 的全体界点所构成的集合称为 E 的边界；记作 $\partial E$ .

注 E 的内点必定属于 E;

E 的外点必定不属于 E;

E 的界点可能属于 E，也可能不属于 E.

只有当 $\partial E \subset E$ 时, E 的外部与 $E^{c}$ 才是两个相同的集合.

# 例 (1)

设平面点集 (见图 16-3)

$$
D = \left\{(x, y) \mid 1 \leq x ^ {2} + y ^ {2} <   4 \right\}. \tag {4}
$$

![](images/a809d773a02b9d31f4347af0d6b7a20916ebf0b83ded21d37e63f009123d238f.jpg)

<details>
<summary>text_image</summary>

y
O 1 2 x
</details>

图16-3

满足 $1 < x^{2} + y^{2} < 4$ 的一切点都是 $D$ 的内点;

满足 $x^{2} + y^{2} = 1$ 的一切点是 D 的界点, 它们都属于 D;

满足 $x^{2} + y^{2} = 4$ 的一切点也是 D 的界点, 但它们都不属于 D.

点 A 与点集 E 的上述关系是按 “内-外” 来区分的.

还可按“疏-密”来区分，即在点 $A$ 的近旁是否密集着 $E$ 中无穷多个点：

(i) 聚点——若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点.

注 1 聚点本身可能属于 E, 也可能不属于 E.

注 2 聚点的上述定义等同于: “在点 A 的任何邻域 $U(A)$ 内都含有 E 中的无穷多个点”.

注 E 的全体聚点所构成的集合称为 E 的导集，记作 $E^{d}$ (或 $E'$ );

又称 $E \cup E^{d}$ 为 E 的闭包, 记作 $\overline{E}$ .

例如, 对于例 1 $D = \left\{(x, y) \mid 1 \leq x^{2} + y^{2} < 4\right\}$ 中的点集 D, 它的导集与闭包同为

$$
D ^ {\mathrm{d}} = \left\{(x, y) \mid 1 \leq x ^ {2} + y ^ {2} \leq 4 \right\} = \bar {D}.
$$

其中满足 $x^{2} + y^{2} = 4$ 的那些聚点不属于 D，而其余所有聚点都属于 D.

(ii) 孤立点——若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点.

注 孤立点必为界点;

内点、不是孤立点的界点必为聚点；

既非聚点，又非孤立点，则必为外点.

# 例 (2)

设点集 $E = \{(p, q) \mid p, q \text{ 为任意整数 }\}$ .

显然, E 中所有点 $(p, q)$ 全为 E 的孤立点; 并有

$$
E ^ {\mathrm{d}} = \varnothing , \quad \text {   int   } E = \varnothing , \quad \partial E = E.
$$

# 3. 一些重要的平面点集

根据点集所属的点所具有的特殊性质, 可来定义一些重要的点集.

开集——若 E 所属的每一点都是 E 的内点（即 $E = \operatorname{int} E$ ），则称 E 为开集.

闭集——若 E 的所有聚点都属于 E （即 $\bar{E} = E$ ），则称 E 为闭集.

——若 E 没有聚点 (即 $E^{d} = \varnothing$ ), 这时也称 E 为闭集. （例：离散点集）

$$
C = \{(x, y) \mid x ^ {2} + y ^ {2} <   r ^ {2} \} \text {是开集}
$$

$$
S = \{(x, y) \mid a \leq x \leq b, c \leq y \leq d \} \text {是闭集}
$$

$$
\mathbb {R} ^ {2} = \{(x, y) \mid - \infty <   x <   + \infty , - \infty <   y <   + \infty \} \text {既是开集又是闭集}
$$

$$
D = \{(x, y) \mid 1 \leq x ^ {2} + y ^ {2} <   4 \} \text {既不是开集又不是闭集.}
$$

在平面点集中, 只有 $R^{2}$ 与 $\varnothing$ 是既开又闭的.

# 3. 一些重要的平面点集

根据点集所属的点所具有的特殊性质, 可来定义一些重要的点集.

开集——若 E 所属的每一点都是 E 的内点（即 $E = \operatorname{int} E$ ），则称 E 为开集.

闭集——若 E 的所有聚点都属于 E （即 $\bar{E} = E$ ），则称 E 为闭集.

——若 E 没有聚点 (即 $E^{d} = \varnothing$ ), 这时也称 E 为闭集. （例：离散点集）

$$
C = \{(x, y) \mid x ^ {2} + y ^ {2} <   r ^ {2} \} \text {是开集}
$$

$$
S = \{(x, y) \mid a \leq x \leq b, c \leq y \leq d \} \text {是闭集}
$$

$$
\mathbb {R} ^ {2} = \{(x, y) \mid - \infty <   x <   + \infty , - \infty <   y <   + \infty \} \text {既是开集又是闭集}
$$

$$
D = \{(x, y) \mid 1 \leq x ^ {2} + y ^ {2} <   4 \} \text {既不是开集又不是闭集.}
$$

在平面点集中, 只有 $R^{2}$ 与 $\varnothing$ 是既开又闭的.

# 3. 一些重要的平面点集

根据点集所属的点所具有的特殊性质, 可来定义一些重要的点集.

开集——若 E 所属的每一点都是 E 的内点（即 $E = \operatorname{int} E$ ），则称 E 为开集.

闭集——若 E 的所有聚点都属于 E （即 $\bar{E} = E$ ），则称 E 为闭集.

——若 E 没有聚点 (即 $E^{d} = \varnothing$ ), 这时也称 E 为闭集. （例：离散点集）

$$
C = \{(x, y) \mid x ^ {2} + y ^ {2} <   r ^ {2} \} \text {是开集}
$$

$$
S = \{(x, y) \mid a \leq x \leq b, c \leq y \leq d \} \text {是闭集}
$$

$$
\mathbb {R} ^ {2} = \{(x, y) \mid - \infty <   x <   + \infty , - \infty <   y <   + \infty \} \text {既是开集又是闭集}
$$

$$
D = \{(x, y) \mid 1 \leq x ^ {2} + y ^ {2} <   4 \} \text {既不是开集又不是闭集.}
$$

在平面点集中, 只有 $R^{2}$ 与 $\varnothing$ 是既开又闭的.

开域——若非空开集 E 具有连通性，即 E 中任意两点之间都可用一条完全含于 E 的有限折线相连接，则称 E 为开域。简单地说，开域就是非空连通开集。

闭域——开域连同其边界所成的集合称为闭域.

区域——开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

不难证明：闭域必为闭集；而闭集不一定为闭域（闭域要有对应的开域。例：离散点集不是闭域）.

C 是开域,

S 是闭域,

$R^{2}$ 既是开域又是闭域,

D 是区域 (既不是开域又不是闭域).

$$
\boldsymbol {G} = \{(x, y) \mid x y > 0 \}, \tag {5}
$$

它是 I、III 两象限之并集。虽然它是开集，但因不具有连通性，所以它既不是开域，也不是区域。

有界点集——对于平面点集 E，若 $\exists r > 0$ ，使得

$$
E \subset U (O; r),
$$

其中 O 是坐标原点 (也可以是其他固定点), 则称 E 为有界点集.

否则就为无界点集（请具体写出定义）.

前面 (2), (3), (4) 都是有界集, (1) 与 (5) 是无界集.

E 为有界点集的另一等价说法是: 存在矩形区域

$$
[ a, b ] \times [ c, d ] \supset E.
$$

此外，点集的有界性还可以用点集的直径来反映．所谓点集 E 的直径，就是

$$
d (E) = \sup _ {P _ {1}, P _ {2} \in E} \rho \left(P _ {1}, P _ {2}\right),
$$

其中 $\rho(P_1, P_2)$ 是 $P_1(x_1, y_1)$ 与 $P_2(x_2, y_2)$ 之间的距离, 即

$$
\rho (P _ {1}, P _ {2}) = \sqrt {(x _ {1} - x _ {2}) ^ {2} + (y _ {1} - y _ {2}) ^ {2}}.
$$

于是，当且仅当 $d(E)$ 为有限值时，E 为有界点集.

根据距离的定义, 不难证明如下三角形不等式:

$$
\rho \left(P _ {1}, P _ {2}\right) \leq \rho \left(P _ {1}, P _ {3}\right) + \rho \left(P _ {2}, P _ {3}\right).
$$

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 <  \delta^2\right\} \text{or}\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y) \mid 0 < (x - x_0)^2 + (y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y) | |x - x_0| < \delta, |y - y_0| < \delta, (x,y) \neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \backslash E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
- 有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta ,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ （或 $E^{\prime}$ ）  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta ,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点，则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ （或 $E^{\prime}$ ）  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的 导集，记作 $E^{\mathrm{d}}$ （或 $E^{\prime}$ ）

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

\- 闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ （或 $E'$ ）  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ （或 $E^{\prime}$ ）  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ （或 $E'$ ）  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta ,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的 导集，记作 $E^{\mathrm{d}}$ （或 $E^{\prime}$ ）  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \backslash E$ ), 则称点 $A$ 是 $E$ 的界点

- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ （或 $E^{\prime}$ ）  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \backslash E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ （或 $E^{\prime}$ ）

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

\- 闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ （或 $E^{\prime}$ ）  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \backslash E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

\- 闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

\- 闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \backslash E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

\- 闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \setminus E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$

\- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$

\- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点

\- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点

\- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \backslash E$ ), 则称点 $A$ 是 $E$ 的界点

\- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点

\- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )

\- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包

\- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点

\- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集

\- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集

\- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集

\- 闭域 开域连同其边界所成的集合称为闭域

\- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.

有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $\mathbf{A}$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \backslash E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
- 有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

邻域 $\left\{(x,y)\mid (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ or $\{(x,y)\mid |x - x_0| <   \delta ,|y - y_0| <   \delta \}$   
- 空心邻域 $\left\{(x,y)\mid 0 < (x - x_0)^2 +(y - y_0)^2 < \delta^2\right\}$ 或 $\{(x,y)|\quad |x - x_0| < \delta,|y - y_0| < \delta,(x,y)\neq (x_0,y_0)\}$   
- 内点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \subset E$ , 则称点 $A$ 是 $E$ 的内点  
- 外点 若 $\exists \delta > 0$ , 使 $U(A; \delta) \cap E = \varnothing$ , 则称点 $A$ 是 $E$ 的外点  
- 界点 若 $\forall \delta > 0$ , 恒有 $U(A; \delta) \cap E \neq \varnothing$ 且 $U(A; \delta) \cap E^{\mathrm{c}} \neq \varnothing$ , (其中 $E^{\mathrm{c}} = \mathbb{R}^{2} \backslash E$ ), 则称点 $A$ 是 $E$ 的界点  
- 聚点 若在 $A$ 的任何空心邻域 $U^{\circ}(A)$ 内都含有 $E$ 中的点, 则称 $A$ 是点集 $E$ 的聚点  
- 导集 $E$ 的全体聚点所构成的集合称为 $E$ 的导集，记作 $E^{\mathrm{d}}$ (或 $E'$ )  
- 闭包 $E \cup E^{\mathrm{d}}$ 为 $E$ 的闭包  
- 孤立点 若点 $A \in E$ , 但不是 $E$ 的聚点 (即有某 $\delta > 0$ , 使得 $U^{\circ}(A; \delta) \cap E = \varnothing$ ), 则称点 $A$ 是 $E$ 的孤立点  
- 开集 若 $E$ 所属的每一点都是 $E$ 的内点（即 $E = \operatorname{int} E$ ），则称 $E$ 为开集  
- 闭集 若 $E$ 的所有聚点都属于 $E$ （即 $\bar{E} = E$ ），则称 $E$ 为闭集  
- 开域 若非空开集 $E$ 具有连通性, 即 $E$ 中任意两点之间都可用一条完全含于 $E$ 的有限折线相连接, 则称 $E$ 为开域. 简单地说, 开域就是非空连通开集  
- 闭域 开域连同其边界所成的集合称为闭域  
- 区域 开域、闭域、开域连同其一部分界点所成的集合，统称为区域.  
- 有界点集 对于平面点集 $E$ , 若 $\exists r > 0$ , 使得 $E \subset U(O; r)$ , 其中 $O$ 是坐标原点 (也可以是其他固定点), 则称 $E$ 为有界点集.

# 例 (3)

证明: 对任何 $S \subset R^{2}$ , $\partial S$ 恒为闭集 ( $\partial S$ 的所有聚点 $\in \partial S$ ).

# 证明.

设 $x_0$ 为 $\partial S$ 的任一聚点（按照聚点定义，它本身可以 $\notin \partial S$ ），欲证 $x_0 \in \partial S$ （即 $x_0$ 亦为 $S$ 的界点）.

为此 $\forall\varepsilon>0$ ，由聚点定义，存在

$$
y \in U ^ {o} (x _ {0}; \varepsilon) \cap \partial S.
$$

再由 $y$ 为界点的定义, $\forall U(y; \delta) \subset U(x_0; \varepsilon)$ , 在 $U(y; \delta)$ 内既有 $S$ 的点, 又有非 $S$ 的点. 由此推知在 $U(x_0; \varepsilon)$ 内既有 $S$ 的点, 又有非 $S$ 的点.

所以，由 $\varepsilon$ 的任意性， $x_0$ 为 $S$ 的界点，即 $x_0 \in \partial S$ ，也就证得 $\partial S$ 为闭集.

![](images/feee7089688ab1362b9b38d15cb81b8bbf9c57c8265f60c923db3a3e0e533a91.jpg)

<details>
<summary>text_image</summary>

U°(x₀;ε)
x₀
y
S
U(y;δ)
∂S
</details>

图16-4

注 类似地可以证明: 对任何点集 $S \subset R^{2}$ ，导集 $S^{d}$ 亦恒为闭集. (留作习题)

例 $(4^{*})$

设 $E \subset R^{2}$ .

$E$ 为闭集 $\Longleftrightarrow E = E\cup \partial E$ 或 $E^{\mathrm{c}} = \operatorname {int}(E^{c}).$

证 下面按循环流程来分别作出证明.

$$
E = E \cup E ^ {\mathrm{d}} \stackrel {{①}} {{\Rightarrow}} E = E \cup \partial E \stackrel {{②}} {{\Rightarrow}} E ^ {\mathrm{c}} = \operatorname{int} (E ^ {\mathrm{c}})
$$

① 已知 E 为闭集 (即 $E = E \cup E^{d}$ ), 欲证 $E = E \cup \partial E$ .

为此 $\forall p \in \partial E, p$ 或是 E 的聚点，或是 E 的孤立点.

1) 若 $p \in E^{\mathrm{d}}$ , 则由 $E^{\mathrm{d}} \subset E$ , 得 $p \in E$ ;  
2) 而孤立点必属于 $E$

从而 $\partial E\subset E$ ，故 $E\cup \partial E\subset E.$

反之显然有 $E \subset E \cup \partial E$ .

综合起来, 便证得 $E = \operatorname{int} E \cup \partial E$ .

$$
E = E \bigcup E ^ {\mathrm{d}} \stackrel {{①}} {{\Rightarrow}} E = E \bigcup \partial E \stackrel {{②}} {{\Rightarrow}} E ^ {\mathrm{c}} = \operatorname{int} (E ^ {\mathrm{c}})
$$

② 已知 $E = E \cup \partial E$ ，欲证 $E^{c} = \operatorname{int}(E^{c})$ .

为此 $\forall p \in E^{c}$ ，则 1) $p \notin E;$

2) 而由假设， $\partial E \subset E$ ，故 $p$ 不是边界点，所以 $p$ 必为 $E$ 的外点，按定义， $\exists \delta > 0$ ，使 $U(p; \delta) \cap E = \varnothing$ 。从而 $U(p; \delta) \subset E^{\mathrm{c}}$ ，故 $p$ 是 $E^{\mathrm{c}}$ 的内点，即 $E^{\mathrm{c}} \subset \operatorname{int}(E^{\mathrm{c}})$ 。反之显然有 $\operatorname{int}(E^{\mathrm{c}}) \subset E^{\mathrm{c}}$ 。

这就证得 $E^{c} = \operatorname{int}(E^{c})$ .

③ 已知 $E^{c} = \operatorname{int}(E^{c})$ ，欲证 $E = E \cup E^{d}$ .

为此 $\forall p\in E^{\mathrm{d}}$ ，据条件可证 $p\in E$ （若不然， $p\in E^{\mathrm{c}}$ ，从而由条件推知 $p\in \operatorname {int}(E^{\mathrm{c}})$ ，故 $\exists \delta >0$ 使 $U(p;\delta)\subset E^{\mathrm{c}}$ ，与 $p$ 为 $E$ 的聚点相矛盾)，故 $E^{\mathrm{d}}\subset E$

$$
E = E \bigcup E ^ {\mathrm{d}} \stackrel {{①}} {{\Rightarrow}} E = E \bigcup \partial E \stackrel {{②}} {{\Rightarrow}} E ^ {\mathrm{c}} = \operatorname{int} (E ^ {\mathrm{c}})
$$

② 已知 $E = E \cup \partial E$ ，欲证 $E^{c} = \operatorname{int}(E^{c})$ .

为此 $\forall p \in E^{c}$ ，则 1) $p \notin E;$

2) 而由假设， $\partial E \subset E$ ，故 $p$ 不是边界点，所以 $p$ 必为 $E$ 的外点，按定义， $\exists \delta > 0$ ，使 $U(p; \delta) \cap E = \varnothing$ 。从而 $U(p; \delta) \subset E^{\mathrm{c}}$ ，故 $p$ 是 $E^{\mathrm{c}}$ 的内点，即 $E^{\mathrm{c}} \subset \operatorname{int}(E^{\mathrm{c}})$ 。反之显然有 $\operatorname{int}(E^{\mathrm{c}}) \subset E^{\mathrm{c}}$ 。

这就证得 $E^{c} = \operatorname{int}(E^{c})$ .

③ 已知 $E^{c} = \operatorname{int}(E^{c})$ ，欲证 $E = E \cup E^{d}$ .

为此 $\forall p\in E^{\mathrm{d}}$ ，据条件可证 $p\in E$ （若不然， $p\in E^{\mathrm{c}}$ ，从而由条件推知 $p\in \operatorname {int}(E^{\mathrm{c}})$ ，故 $\exists \delta >0$ 使 $U(p;\delta)\subset E^{\mathrm{c}}$ ，与 $p$ 为 $E$ 的聚点相矛盾)，故 $E^{\mathrm{d}}\subset E$

# 注 此例指出了如下两个重要结论:

(i) 闭集也可用“ $E = E \cup \partial E$ ”来定义（只是使用起来一般不如“ $E = E \cup E^{\mathrm{d}}$ ”方便，因为有关聚点有许多便于应用的性质).

(ii) 闭集与开集具有对偶性质——闭集的余集为开集；开集的余集为闭集。利用此性质，有时可以通过讨论 $E^c$ 来认识 $E$ 。

# 例 (5)

以下两种说法在一般情形下为什么是错的？

(i) 既然说开域是 “非空连通开集”，那么闭域就是 “非空连通闭集”；  
(ii) 要判别一个点集 $D$ 是否是闭域, 只要看其去除边界后所得的是否为一开域, 即 “若 $D \backslash \partial D$ 为开域, 则 $D$ 必为闭域”.

答 (i) 例如取 $S = \{(x, y) \mid xy \geq 0\}$ , 这是一个非空连通闭集.

但因它是 $G = \{(x, y) \mid xy > 0\}$ 与其边界（二坐标轴）的并集（即 $S = G \cup \partial G$ ），从而因为 $G$ 不是开域，故 $S$ 不是闭域（不符合闭域的定义，定义为：开域连同其边界所成的集合称为闭域）.

![](images/b5dece17667841cfcb1af014ccefbfa8647b5e777ae337177491f3d3378b63e6.jpg)

<details>
<summary>text_image</summary>

D
</details>

(a)

![](images/6c84c2bc86c6f33c3b4b7de88e55f1a950e3f2eb09acaaee415deb73a0e374a7.jpg)

<details>
<summary>text_image</summary>

E
</details>

(b)

![](images/f56ffa9941163cb82bdea650b677a4da0424900d5f103b250c2af074cfa1a34d.jpg)

<details>
<summary>text_image</summary>

F
</details>

(c)

(ii) 如图所示, (a) 中的点集为 D;

(b) 中的点集为 $E = D \backslash \partial D;$   
(c) 中的点集为 $F = E \cup \partial E$ .

易见 E 为一开域, 据定义 F 则为闭域; 然而

$$
D \neq E \cup \partial E = F,
$$

故 D 不是闭域, 从而 $\partial(D\backslash\partial D)$ 与 $\partial D$ 不一定相同.