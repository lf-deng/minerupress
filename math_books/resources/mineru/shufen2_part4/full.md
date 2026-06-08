# 定义 (2 梯度)

若 $f(x,y,z)$ 在 $P_0(x_0,y_0,z_0)$ 存在对所有自变量的偏导数，则称向量 $(f_x(P_0),f_y(P_0),f_z(P_0))$ 为函数 $f$ 在点 $P_0$ 的梯度，记作 $\operatorname{grad}f(P_0) = (f_x(P_0),f_y(P_0),f_z(P_0)).$ $\operatorname{grad}f(P_0)$ 的长度（或模）为 $|\operatorname{grad}f(P_0)| = \sqrt{f_x(P_0)^2 + f_y(P_0)^2 + f_z(P_0)^2}$

在定理 17.6 的条件下, 若记 $\vec{l}$ 方向上的单位向量为

$$
\vec {l _ {0}} = (\cos \alpha , \cos \beta , \cos \gamma),
$$

则方向导数计算公式（1）又可写成

$$
f _ {\bar {l}} (P _ {0}) = \mathrm{grad} f (P _ {0}) \cdot \vec {l _ {0}} = | \mathrm{grad} f (P _ {0}) | \cos \theta .
$$

这里 $\theta$ 是梯度向量 $\operatorname{grad} f(P_0)$ 与 $\vec{l}_0$ 的夹角.

因此, 当 $\theta = 0$ 时, $f_{\vec{l}}(P_0)$ 取得最大值 $|\operatorname{grad} f(P_0)|$ . 这就是说, 当 $f$ 在点 $P_0$ 可微时, $f$ 在点 $P_0$ 的梯度方向是 $f$ 的值增长最快的方向, 且沿这一方向的变化率就是梯度的模;

而当 $\vec{l}$ 与梯度向量反方向 $(\theta = \pi)$ 时，方向导数取得最小值 $-|\mathrm{grad}f(P_0)|$

# 例 (3)

设 $f(x,y,z) = xy^{2} + yz^{3}$ , 试求 $f$ 在点 $P_0(2, -1, 1)$ 处的梯度及它的模.

解 易得 $f_{x}(P_{0})=1, f_{y}(P_{0})=-3, f_{z}(P_{0})=-3$ ，所以

$$
\operatorname{grad} f \left(P _ {0}\right) = (1, - 3, - 3),
$$

$$
| \mathrm{grad} f (P _ {0}) | = \sqrt {1 ^ {2} + (- 3) ^ {2} + (- 3) ^ {2}} = \sqrt {1 9}
$$

# 方向导数

Define $\phi (\alpha) = f\left(\pmb {x}^{*} + \alpha \pmb {d}\right)$ for $\alpha \in [0,\alpha_0]$ , then

$$
\phi^ {\prime} (0) = \left\{ \begin{array}{l l} \lim _ {\alpha \to 0 ^ {+}} \frac {\phi (\alpha) - \phi (0)}{\alpha} = \lim _ {\alpha \to 0 ^ {+}} \frac {f (\boldsymbol {x} ^ {*} + \alpha \boldsymbol {d}) - f (\boldsymbol {x} ^ {*})}{\alpha} & \text {Def} \\ \nabla f \left(\boldsymbol {x} ^ {*}\right) \cdot \boldsymbol {d} & \text {Chain rule} \end{array} \right.
$$

# 梯度下降法

![](images/93537f5761a873c1608d21a5f133f193825592ab9f4705b2b1c2d5af4d38215c.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
    A["input i=1.5"] -->|w=0.8| B["1.2 output (a)"]
    C["optimization"] --> B
    B -->|Error AKA cost| D["0.5 desired output (y)"]
    E["output (a)"] -.-> D
    F["i=1.5"] -->|w=?| G["0.5 desired output (y)"]
    style A fill:#fff,stroke:#000
    style C fill:#fff,stroke:#000
    style B fill:#fff,stroke:#000
    style D fill:#fff,stroke:#000
    style E fill:#fff,stroke:#000
    style F fill:#fff,stroke:#000
```
</details>

$$
\min _ {w} f = \frac {1}{2} (1. 5 w - 1. 2) ^ {2}
$$

$$
w _ {k + 1} = w _ {k} - \alpha \nabla f (x _ {k}) = w _ {k} - \alpha (1. 5 w _ {k} - 1. 2) \cdot 1. 5
$$

# 梯度下降法

![](images/886aa7174152116c7bb22a81a279999b1727810c6c2220ae862cb30c9069c8e3.jpg)

<details>
<summary>text_image</summary>

c₀ > c₁
f=c₀
f=c₁
x⁺ • ... 
x⁽⁰⁾
x⁽¹⁾
</details>

Figure 8.7 Steepest descent method in search for minimizer in a narrow valley.

# 作业

p. 131

1、3、5

# 数学分析

2025-2026 (2)

Ch. 17d

# 沈超敏

# 计算机科学与技术学院

# 第十七章 多元函数微分学

# §4 泰勒公式与极值问题

1. 高阶偏导数  
2. 中值定理和泰勒公式  
3. 极值问题

# 高阶偏导数

由于 $z = f(x,y)$ 的偏导数 $f_{x}(x,y),f_{y}(x,y)$ 一般仍然是 $x,y$ 的函数，如果它们关于 $x$ 与 $y$ 的偏导数也存在，说明 $f$ 具有二阶偏导数.

二元函数的二阶偏导数有如下四种形式:

$$
\begin{array}{l} f _ {x x} (x, y) = \frac {\partial^ {2} z}{\partial x ^ {2}} = \frac {\partial}{\partial x} \left(\frac {\partial z}{\partial x}\right), f _ {x y} (x, y) = \frac {\partial^ {2} z}{\partial x \partial y} = \frac {\partial}{\partial y} \left(\frac {\partial z}{\partial x}\right), \\ f _ {y x} (x, y) = \frac {\partial^ {2} z}{\partial y \partial x} = \frac {\partial}{\partial x} \left(\frac {\partial z}{\partial y}\right), f _ {y y} (x, y) = \frac {\partial^ {2} z}{\partial y ^ {2}} = \frac {\partial}{\partial y} \left(\frac {\partial z}{\partial y}\right). \\ \end{array}
$$

其中 $f_{xy}, f_{yx}$ 这两个既有 x，又有 y 的高阶偏导数称为混合偏导数。

类似地可以定义更高阶的偏导数，例如 $z = f(x,y)$ 的的三阶偏导数共有八种情况：

$$
\frac {\partial}{\partial x} \left(\frac {\partial z}{\partial x ^ {2}}\right) = \frac {\partial^ {3} z}{\partial x ^ {3}} = f _ {x ^ {3}} (x, y)
$$

$$
\frac {\partial}{\partial y} \left(\frac {\partial z}{\partial x ^ {2}}\right) = \frac {\partial^ {2} z}{\partial x ^ {2} \partial y} = f _ {x ^ {2} y} (x, y)
$$

$$
f _ {x y x} (x, y), \quad f _ {x y ^ {2}} (x, y), \quad f _ {y ^ {3}} (x, y),
$$

$$
f _ {y ^ {2} x} (x, y), \quad f _ {y x y} (x, y), \quad f _ {y x ^ {2}} (x, y).
$$

# 例 (1)

求函数 $z = \mathrm{e}^{x + 2y}$ 的所有二阶偏导数和 $\frac{\partial^3z}{\partial y\partial x^2}$ .

解 由于 $\frac{\partial z}{\partial x} = \mathrm{e}^{x + 2y}$ , $\frac{\partial z}{\partial y} = 2\mathrm{e}^{x + 2y}$ , 因此有

$$
\frac {\partial^ {2} z}{\partial x ^ {2}} = \frac {\partial}{\partial x} \left(\mathrm{e} ^ {x + 2 y}\right) = \mathrm{e} ^ {x + 2 y}
$$

$$
\frac {\partial^ {2} z}{\partial y ^ {2}} = \frac {\partial}{\partial y} \left(2 \mathrm{e} ^ {x + 2 y}\right) = 4 e ^ {x + 2 y}
$$

$$
\frac {\partial^ {2} z}{\partial x \partial y} = \frac {\partial}{\partial y} \left(\mathrm{e} ^ {x + 2 y}\right) = 2 \mathrm{e} ^ {x + 2 y};
$$

$$
\frac {\partial^ {2} z}{\partial y \partial x} = \frac {\partial}{\partial x} \left(2 \mathrm{e} ^ {x + 2 y}\right) = 2 \mathrm{e} ^ {x + 2 y};
$$

$$
{\frac {\partial^ {3} z}{\partial y \partial x ^ {2}}} = {\frac {\partial}{\partial x}} \left({\frac {\partial^ {2} z}{\partial y \partial x}}\right) = {\frac {\partial}{\partial x}} \left(2 \mathrm{e} ^ {x + 2 y}\right) = 2 \mathrm{e} ^ {x + 2 y}.
$$

# 例 (2)

求函数 $z = \arctan \frac{y}{x}$ 的所有二阶偏导数.

解 因为 $\frac{\partial z}{\partial x} = \frac{-y}{x^2 + y^2}, \frac{\partial z}{\partial y} = \frac{x}{x^2 + y^2}$ ，所以二阶偏导数为

$$
\frac {\partial^ {2} z}{\partial x ^ {2}} = \frac {\partial}{\partial x} \left(\frac {- y}{x ^ {2} + y ^ {2}}\right) = \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}},
$$

$$
{\frac {\partial^ {2} z}{\partial y ^ {2}}} = {\frac {\partial}{\partial y}} \left({\frac {x}{x ^ {2} + y ^ {2}}}\right) = {\frac {- 2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}}.
$$

$$
\frac {\partial^ {2} z}{\partial x \partial y} = \frac {\partial}{\partial y} \left(\frac {- y}{x ^ {2} + y ^ {2}}\right) = - \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}},
$$

$$
\frac {\partial^ {2} z}{\partial y \partial x} = \frac {\partial}{\partial x} \left(\frac {x}{x ^ {2} + y ^ {2}}\right) = - \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}},
$$

注意 在上面两个例子中都有

$$
\frac {\partial^ {2} z}{\partial x \partial y} = \frac {\partial^ {2} z}{\partial y \partial x},
$$

即先对 x、后对 y 与先对 y、后对 x 的两个二阶偏导数相等.

但是这个结论并不对任何函数都成立，例如

# 一个例子：混合偏导可能不相等

# 构造函数

$$
f (x, y) = \left\{ \begin{array}{l l} x y, & | x | <   | y |, \\ 2 x y, & | x | \geq | y |. \end{array} \right.
$$

在原点 $(0,0)$ 处的混合偏导数

先 $x$ 后 $y$

固定 $y \neq 0$ ，当 $x \to 0$ 时，

$$
| x | <   | y |
$$

所以

$$
f (x, y) = x y.
$$

因此

$$
f _ {x} (0, y) = y.
$$

于是

$$
f _ {x y} (0, 0) = \lim _ {y \to 0} \frac {f _ {x} (0 , y) - f _ {x} (0 , 0)}{y} = 1.
$$

先 $y$ 后 $x$

固定 $x \neq 0$ ，当 $y \to 0$ 时，

$$
| x | \geq | y |
$$

所以

$$
f (x, y) = 2 x y.
$$

因此

$$
f _ {y} (x, 0) = 2 x.
$$

于是

$$
f _ {y x} (0, 0) = \lim _ {x \to 0} \frac {f _ {y} (x , 0) - f _ {y} (0 , 0)}{x} = 2.
$$

例

$$
f (x, y) = \left\{ \begin{array}{c l} x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

其一阶偏导数为

$$
f _ {x} (x, y) = \left\{ \begin{array}{l l} \frac {y \big (x ^ {4} + 4 x ^ {2} y ^ {2} - y ^ {4} \big)}{(x ^ {2} + y ^ {2}) ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0; \end{array} \right.
$$

$$
f _ {y} (x, y) = \left\{ \begin{array}{l l} \frac {x \big (x ^ {4} - 4 x ^ {2} y ^ {2} - y ^ {4} \big)}{(x ^ {2} + y ^ {2}) ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

$$
f _ {x y} (0, 0) = \lim _ {\Delta y \rightarrow 0} \frac {f _ {x} (0 , \Delta y) - f _ {x} (0 , 0)}{\Delta y} = \lim _ {\Delta y \rightarrow 0} \frac {- \Delta y}{\Delta y} = - 1,
$$

$$
f _ {y x} (0, 0) = \lim _ {\Delta x \rightarrow 0} \frac {f _ {y} (\Delta x , 0) - f _ {y} (0 , 0)}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {\Delta x}{\Delta x} = 1.
$$

例

$$
f (x, y) = \left\{ \begin{array}{c l} x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

其一阶偏导数为

$$
f _ {x} (x, y) = \left\{ \begin{array}{l l} \frac {y \big (x ^ {4} + 4 x ^ {2} y ^ {2} - y ^ {4} \big)}{(x ^ {2} + y ^ {2}) ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0; \end{array} \right.
$$

$$
f _ {y} (x, y) = \left\{ \begin{array}{l l} \frac {x \big (x ^ {4} - 4 x ^ {2} y ^ {2} - y ^ {4} \big)}{(x ^ {2} + y ^ {2}) ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

$$
f _ {x y} (0, 0) = \lim _ {\Delta y \rightarrow 0} \frac {f _ {x} (0 , \Delta y) - f _ {x} (0 , 0)}{\Delta y} = \lim _ {\Delta y \rightarrow 0} \frac {- \Delta y}{\Delta y} = - 1,
$$

$$
f _ {y x} (0, 0) = \lim _ {\Delta x \rightarrow 0} \frac {f _ {y} (\Delta x , 0) - f _ {y} (0 , 0)}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {\Delta x}{\Delta x} = 1.
$$

# 例

$$
f (x, y) = \left\{ \begin{array}{c l} x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

其一阶偏导数为

$$
f _ {x} (x, y) = \left\{ \begin{array}{l l} \frac {y \big (x ^ {4} + 4 x ^ {2} y ^ {2} - y ^ {4} \big)}{(x ^ {2} + y ^ {2}) ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0; \end{array} \right.
$$

$$
f _ {y} (x, y) = \left\{ \begin{array}{l l} \frac {x \big (x ^ {4} - 4 x ^ {2} y ^ {2} - y ^ {4} \big)}{(x ^ {2} + y ^ {2}) ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

$$
f _ {x y} (0, 0) = \lim _ {\Delta y \to 0} \frac {f _ {x} (0 , \Delta y) - f _ {x} (0 , 0)}{\Delta y} = \lim _ {\Delta y \to 0} \frac {- \Delta y}{\Delta y} = - 1,
$$

$$
f _ {y x} (0, 0) = \lim _ {\Delta x \rightarrow 0} \frac {f _ {y} (\Delta x , 0) - f _ {y} (0 , 0)}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {\Delta x}{\Delta x} = 1.
$$

# 例

$$
f (x, y) = \left\{ \begin{array}{c l} x y \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

其一阶偏导数为

$$
f _ {x} (x, y) = \left\{ \begin{array}{l l} \frac {y \big (x ^ {4} + 4 x ^ {2} y ^ {2} - y ^ {4} \big)}{(x ^ {2} + y ^ {2}) ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0; \end{array} \right.
$$

$$
f _ {y} (x, y) = \left\{ \begin{array}{l l} \frac {x \big (x ^ {4} - 4 x ^ {2} y ^ {2} - y ^ {4} \big)}{(x ^ {2} + y ^ {2}) ^ {2}}, & x ^ {2} + y ^ {2} \neq 0, \\ 0, & x ^ {2} + y ^ {2} = 0. \end{array} \right.
$$

$$
f _ {x y} (0, 0) = \lim _ {\Delta y \to 0} \frac {f _ {x} (0 , \Delta y) - f _ {x} (0 , 0)}{\Delta y} = \lim _ {\Delta y \to 0} \frac {- \Delta y}{\Delta y} = - 1,
$$

$$
f _ {y x} (0, 0) = \lim _ {\Delta x \rightarrow 0} \frac {f _ {y} (\Delta x , 0) - f _ {y} (0 , 0)}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {\Delta x}{\Delta x} = 1.
$$

由此看到, 这两个混合偏导数与求导顺序有关.

在什么条件下混合偏导数与求导顺序无关呢？

为此，先按定义把 $f_{xy}(x_0, y_0)$ 与 $f_{yx}(x_0, y_0)$ 表示成极限形式。由于

$$
f _ {x} (x, y) = \lim _ {\Delta x \to 0} \frac {f (x + \Delta x , y) - f (x , y)}{\Delta x},
$$

因此有

$$
\begin{array}{l} f _ {x y} \left(x _ {0}, y _ {0}\right) = \lim _ {\Delta y \rightarrow 0} \frac {f _ {x} \left(x _ {0} , y _ {0} + \Delta y\right) - f _ {x} \left(x _ {0} , y _ {0}\right)}{\Delta y} \\ = \lim _ {\Delta y \to 0} \frac {1}{\Delta y} \left[ \lim _ {\Delta x \to 0} \frac {f (x _ {0} + \Delta x , y _ {0} + \Delta y) - f (x _ {0} , y _ {0} + \Delta y)}{\Delta x} \right. \\ \left. - \lim _ {\Delta x \rightarrow 0} \frac {f \left(x _ {0} + \Delta x , y _ {0}\right) - f \left(x _ {0} , y _ {0}\right)}{\Delta x} \right] \\ \end{array}
$$

$$
\begin{array}{l} f _ {x y} \left(x _ {0}, y _ {0}\right) = \lim _ {\Delta y \rightarrow 0} \lim _ {\Delta x \rightarrow 0} \frac {1}{\Delta x \Delta y} [ f (x _ {0} + \Delta x, y _ {0} + \Delta y) \tag {1} \\ \left. - f \left(x _ {0}, y _ {0} + \Delta y\right) - f \left(x _ {0} + \Delta x, y _ {0}\right) + f \left(x _ {0}, y _ {0}\right) \right]; \\ \end{array}
$$

类似地有

$$
\begin{array}{l} f _ {y x} \left(x _ {0}, y _ {0}\right) = \lim _ {\Delta x \rightarrow 0} \lim _ {\Delta y \rightarrow 0} \frac {1}{\Delta x \Delta y} [ f (x _ {0} + \Delta x, y _ {0} + \Delta y) \tag {2} \\ \left. - f \left(x _ {0} + \Delta x, y _ {0}\right) - f \left(x _ {0}, y _ {0} + \Delta y\right) + f \left(x _ {0}, y _ {0}\right) \right]. \\ \end{array}
$$

为使 $f_{xy}(x_0, y_0) = f_{yx}(x_0, y_0)$ 成立，必须使 (1)、(2) 这两个累次极限相等。下述定理给出了使 (1) 与 (2) 相等的一个充分条件。

# 定理 (17.7)

若 $f_{xy}(x,y)$ 与 $f_{yx}(x,y)$ 都在点 $(x_0,y_0)$ 连续，则

$$
f _ {x y} \left(x _ {0}, y _ {0}\right) = f _ {y x} \left(x _ {0}, y _ {0}\right). \tag {3}
$$

证令

$$
F (\Delta x, \Delta y) = f (x _ {0} + \Delta x, y _ {0} + \Delta y) - f (x _ {0} + \Delta x, y _ {0})
$$

$$
- f \left(x _ {0}, y _ {0} + \Delta y\right) + f \left(x _ {0}, y _ {0}\right),
$$

i)

$$
\varphi (x) = f \left(x, y _ {0} + \Delta y\right) - f \left(x, y _ {0}\right).
$$

于是有

$$
F (\Delta x, \Delta y) = \varphi (x _ {0} + \Delta x) - \varphi (x _ {0}). \tag {4}
$$

对 $\varphi$ 应用微分中值定理, $\exists\theta_{1}\in(0,1)$ , 使得

$$
\begin{array}{l} \varphi \left(x _ {0} + \Delta x\right) - \varphi \left(x _ {0}\right) = \varphi^ {\prime} \left(x _ {0} + \theta_ {1} \Delta x\right) \Delta x \\ = \left[ f _ {x} \left(x _ {0} + \theta_ {1} \Delta x, y _ {0} + \Delta y\right) - f _ {x} \left(x _ {0} + \theta_ {1} \Delta x, y _ {0}\right) \right] \Delta x \\ \end{array}
$$

又 $f_{x}(x_{0} + \theta_{1}\Delta x,y)$ 作为 $y$ 的可导函数，再使用微分中值定理， $\exists \theta_2\in (0,1)$ ，使上式化为

$$
\varphi \left(x _ {0} + \Delta x\right) - \varphi \left(x _ {0}\right) = f _ {x y} \left(x _ {0} + \theta_ {1} \Delta x, y _ {0} + \theta_ {2} \Delta y\right) \Delta x \Delta y.
$$

由（4）则有

$$
\begin{array}{l} F (\Delta x, \Delta y) = f _ {x y} \left(x _ {0} + \theta_ {1} \Delta x, y _ {0} + \theta_ {2} \Delta y\right) \Delta x \Delta y \\ (0 <   \theta_ {1}, \theta_ {2} <   1). \\ \end{array}
$$

ii）为了得到 $f_{yx}$ ，再令

$$
\psi (y) = f \left(x _ {0} + \Delta x, y\right) - f \left(x _ {0}, y\right)
$$

则有

$$
\begin{array}{l} F (\Delta x, \Delta y) = f (x _ {0} + \Delta x, y _ {0} + \Delta y) - f (x _ {0}, y _ {0}) \\ - f \left(x _ {0}, y _ {0} + \Delta y\right) + f \left(x _ {0}, y _ {0}\right) = \psi \left(y _ {0} + \Delta y\right) - \psi \left(y _ {0}\right). \\ \end{array}
$$

用前面相同的方法，又可得到

$$
\begin{array}{l} F (\Delta x, \Delta y) = f _ {y x} \left(x _ {0} + \theta_ {3} \Delta x, y _ {0} + \theta_ {4} \Delta y\right) \Delta x \Delta y \\ \left(0 <   \theta_ {3}, \theta_ {4} <   1\right). \\ \end{array}
$$

iii）当 $\Delta x, \Delta y$ 不为零时，由 (5)，(6) 两式又得

$$
\begin{array}{l} f _ {x y} \left(x _ {0} + \theta_ {1} \Delta x, y _ {0} + \theta_ {2} \Delta y\right) = f _ {y x} \left(x _ {0} + \theta_ {3} \Delta x, y _ {0} + \theta_ {4} \Delta y\right) \\ (0 <   \theta_ {1}, \theta_ {2}, \theta_ {3}, \theta_ {4} <   1) \\ \end{array}
$$

由定理假设 $f_{xy}(x,y)$ 与 $f_{yx}(x,y)$ 都在点 $(x_{0},y_{0})$ 连续, 故当 $\Delta x \rightarrow 0, \Delta y \rightarrow 0$ 时, (7) 式的两边的极限存在且相等, 这就得到所要证明的 (3) 式.

注1若二元函数 $f(x,y)$ 在某一点存在直到 $n$ 阶的连续混合偏导数，则在这一点的所有 $m$ $(m\leq n)$ 阶混合偏导数都与求导顺序无关.

注2这个定理对 $n$ 元函数的混合偏导数也成立.例如三元函数 $f(x,y,z)$ 的如下六个三阶混合偏导数

$$
\begin{array}{l} f _ {x y z} (x, y, z), f _ {x z y} (x, y, z), f _ {y z x} (x, y, z), \\ f _ {y x z} (x, y, z), f _ {z x y} (x, y, z), f _ {z y x} (x, y, z) \\ \end{array}
$$

若在某一点都连续，则它们在这一点都相等。

今后在牵涉求导顺序问题时，除特别指出外，一般都假设相应阶数的混合偏导数连续.

注1若二元函数 $f(x,y)$ 在某一点存在直到 $n$ 阶的连续混合偏导数，则在这一点的所有 $m$ $(m\leq n)$ 阶混合偏导数都与求导顺序无关.

注2这个定理对 $n$ 元函数的混合偏导数也成立.例如三元函数 $f(x,y,z)$ 的如下六个三阶混合偏导数

$$
f _ {x y z} (x, y, z), f _ {x z y} (x, y, z), f _ {y z x} (x, y, z),
$$

$$
f _ {y x z} (x, y, z), f _ {z x y} (x, y, z), f _ {z y x} (x, y, z)
$$

若在某一点都连续，则它们在这一点都相等.

今后在牵涉求导顺序问题时，除特别指出外，一般都假设相应阶数的混合偏导数连续.

# 复合函数的高阶偏导数

设

$$
z = f (x, y), \quad x = \varphi (s, t), \quad y = \psi (s, t).
$$

若函数 $f, \varphi, \psi$ 都具有连续的二阶偏导数，则复合函数 $z = f(\varphi(s, t), \psi(s, t))$ 对于 $s, t$ 同样存在二阶连续偏导数。具体计算如下：

$$
{\frac {\partial z}{\partial s}} = {\frac {\partial z}{\partial x}} {\frac {\partial x}{\partial s}} + {\frac {\partial z}{\partial y}} {\frac {\partial y}{\partial s}}, \quad {\frac {\partial z}{\partial t}} = {\frac {\partial z}{\partial x}} {\frac {\partial x}{\partial t}} + {\frac {\partial z}{\partial y}} {\frac {\partial y}{\partial t}}
$$

显然 $\frac{\partial z}{\partial s}$ 与 $\frac{\partial z}{\partial t}$ 仍是 $s, t$ 的复合函数，其中 $\frac{\partial z}{\partial x}, \frac{\partial z}{\partial y}$ 是 $x, y$ 的函数， $\frac{\partial x}{\partial s}, \frac{\partial x}{\partial t}, \frac{\partial y}{\partial s}, \frac{\partial y}{\partial t}$ 是 $s, t$ 的函数。继续求 $z$ 关于 $s, t$ 的二阶偏导数：

$$
\begin{array}{l} \frac {\partial^ {2} z}{\partial s ^ {2}} = \frac {\partial}{\partial s} \left(\frac {\partial z}{\partial x}\right) \frac {\partial x}{\partial s} + \frac {\partial z}{\partial x} \cdot \frac {\partial}{\partial s} \left(\frac {\partial x}{\partial s}\right) \\ + \frac {\partial}{\partial s} \left(\frac {\partial z}{\partial y}\right) \frac {\partial y}{\partial s} + \frac {\partial z}{\partial y} \cdot \frac {\partial}{\partial s} \left(\frac {\partial y}{\partial s}\right) \\ = \left(\frac {\partial^ {2} z}{\partial x ^ {2}} \cdot \frac {\partial x}{\partial s} + \frac {\partial^ {2} z}{\partial x \partial y} \cdot \frac {\partial y}{\partial s}\right) \frac {\partial x}{\partial s} + \frac {\partial z}{\partial x} \cdot \frac {\partial^ {2} x}{\partial s ^ {2}} \\ + \left(\frac {\partial^ {2} z}{\partial y \partial x} \cdot \frac {\partial x}{\partial s} + \frac {\partial^ {2} z}{\partial y ^ {2}} \cdot \frac {\partial y}{\partial s}\right) \frac {\partial y}{\partial s} + \frac {\partial z}{\partial y} \cdot \frac {\partial^ {2} y}{\partial s ^ {2}} \\ = \frac {\partial^ {2} z}{\partial x ^ {2}} \left(\frac {\partial x}{\partial s}\right) ^ {2} + 2 \frac {\partial^ {2} z}{\partial x \partial y} \cdot \frac {\partial x}{\partial s} \cdot \frac {\partial y}{\partial s} \\ + \frac {\partial^ {2} z}{\partial y ^ {2}} \left(\frac {\partial y}{\partial s}\right) ^ {2} + \frac {\partial z}{\partial x} \cdot \frac {\partial^ {2} x}{\partial s ^ {2}} + \frac {\partial z}{\partial y} \cdot \frac {\partial^ {2} y}{\partial s ^ {2}}. \\ \end{array}
$$

# 同理可得

$$
\begin{array}{l} \frac {\partial^ {2} z}{\partial t ^ {2}} = \frac {\partial^ {2} z}{\partial x ^ {2}} \left(\frac {\partial x}{\partial t}\right) ^ {2} + 2 \frac {\partial^ {2} z}{\partial x \partial y} \cdot \frac {\partial x}{\partial t} \cdot \frac {\partial y}{\partial t} \\ + \frac {\partial^ {2} z}{\partial y ^ {2}} \left(\frac {\partial y}{\partial t}\right) ^ {2} + \frac {\partial z}{\partial x} \cdot \frac {\partial^ {2} x}{\partial t ^ {2}} + \frac {\partial z}{\partial y} \cdot \frac {\partial^ {2} y}{\partial t ^ {2}}; \\ \end{array}
$$

$$
\begin{array}{l} \frac {\partial^ {2} z}{\partial s \partial t} = \frac {\partial^ {2} z}{\partial x ^ {2}} \cdot \frac {\partial x}{\partial s} \cdot \frac {\partial x}{\partial t} + \frac {\partial^ {2} z}{\partial x \partial y} \left(\frac {\partial x}{\partial s} \cdot \frac {\partial y}{\partial t} + \frac {\partial x}{\partial t} \cdot \frac {\partial y}{\partial s}\right) \\ + \frac {\partial^ {2} z}{\partial y ^ {2}} \cdot \frac {\partial y}{\partial s} \cdot \frac {\partial y}{\partial t} + \frac {\partial z}{\partial x} \cdot \frac {\partial^ {2} x}{\partial s \partial t} + \frac {\partial z}{\partial y} \cdot \frac {\partial^ {2} y}{\partial s \partial t} \\ \end{array}
$$

$$
\frac {\partial^ {2} z}{\partial t \partial s} = \frac {\partial^ {2} z}{\partial s \partial t}.
$$

# 例 (3)

设 $z = f\left(x,\frac{x}{y}\right)$ ，求 $\frac{\partial^2z}{\partial x^2},\frac{\partial^2z}{\partial x\partial y}.$

解 这里 z 是以 x, y 为自变量的复合函数，它也可以改写成如下形式:

$$
z = f (u, v), \quad u = x, \quad v = \frac {x}{y}.
$$

由复合函数求导公式，有

$$
{\frac {\partial z}{\partial x}} = {\frac {\partial f}{\partial u}} \cdot {\frac {\partial u}{\partial x}} + {\frac {\partial f}{\partial v}} \cdot {\frac {\partial \pmb {v}}{\partial x}} = {\frac {\partial f}{\partial u}} + {\frac {1}{y}} \cdot {\frac {\partial f}{\partial v}}.
$$

注意, 这里 $\frac{\partial f}{\partial u}, \frac{\partial f}{\partial v}$ 仍是以 $u, v$ 为中间变量, $x, y$ 为自变量的复合函数.

所以

$$
\begin{array}{l} \frac {\partial^ {2} z}{\partial x ^ {2}} = \frac {\partial}{\partial x} \left(\frac {\partial f}{\partial u} + \frac {1}{y} \cdot \frac {\partial f}{\partial v}\right) \\ = \frac {\partial^ {2} f}{\partial u ^ {2}} \cdot \frac {\partial u}{\partial x} + \frac {\partial^ {2} f}{\partial u \partial v} \cdot \frac {\partial v}{\partial x} + \frac {1}{y} \cdot \left(\frac {\partial^ {2} f}{\partial v \partial u} \cdot \frac {\partial u}{\partial x} + \frac {\partial^ {2} f}{\partial v ^ {2}} \cdot \frac {\partial v}{\partial x}\right) \\ = \frac {\partial^ {2} f}{\partial u ^ {2}} + \frac {2}{y} \cdot \frac {\partial^ {2} f}{\partial u \partial v} + \frac {1}{y ^ {2}} \cdot \frac {\partial^ {2} f}{\partial v ^ {2}} \\ \end{array}
$$

$$
\begin{array}{l} \frac {\partial^ {2} z}{\partial x \partial y} = \frac {\partial}{\partial y} \left(\frac {\partial f}{\partial u} + \frac {1}{y} \cdot \frac {\partial f}{\partial v}\right) \\ = \frac {\partial^ {2} f}{\partial u ^ {2}} \cdot \frac {\partial u}{\partial y} + \frac {\partial^ {2} f}{\partial u \partial v} \cdot \frac {\partial v}{\partial y} - \frac {1}{y ^ {2}} \cdot \frac {\partial f}{\partial v} \\ + \frac {1}{y} \cdot \left(\frac {\partial^ {2} f}{\partial v \partial u} \cdot \frac {\partial u}{\partial y} + \frac {\partial^ {2} f}{\partial v ^ {2}} \cdot \frac {\partial v}{\partial y}\right) \\ = - \frac {x}{y ^ {2}} \cdot \frac {\partial^ {2} f}{\partial u \partial v} - \frac {x}{y ^ {3}} \cdot \frac {\partial^ {2} f}{\partial v ^ {2}} - \frac {1}{y ^ {2}} \cdot \frac {\partial f}{\partial v}. \\ \end{array}
$$

# 中值定理和泰勒公式

二元函数的中值公式和泰勒公式, 与一元函数的拉格朗日公式和泰勒公式相仿对于 $n(n > 2)$ 元函数也有相同的公式, 只是形式上更复杂一些.

先介绍凸区域. 若区域 D 上任意两点的连线都含于 D, 则称 D 为凸区域 (图 17-6).

![](images/04ee5d6df44ebb6a89cea8dc833fa1e6e678f3774d0db0ac80e5de81461722c5.jpg)

<details>
<summary>text_image</summary>

D
P₁ ∀P ∈ D P₂
</details>

凸

![](images/b3024f73a2111fe631cd0403375e97a1341a8cb8788f9ceffeaca8ad9f003f32.jpg)

<details>
<summary>text_image</summary>

P₂
∃ P∉D
D
P₁
</details>

非凸

i.e., 若 $D$ 为凸区域, 则对任意两点 $P_{1}(x_{1},y_{1}), P_{2}(x_{2},y_{2}) \in D$ , 和一切 $\lambda (0\leq \lambda \leq 1)$ , 恒有

$$
P \left(x _ {1} + \lambda \left(x _ {2} - x _ {1}\right), y _ {1} + \lambda \left(y _ {2} - y _ {1}\right)\right) \in D.
$$

# 定理 (17.8 (中值定理))

设 $f(x,y)$ 在凸区域 $D\subset \mathbb{R}^2$ 上连续，在 $D$ 的所有内点都可微，则对 $D$ 内任意两点 $P(a,b)$ $Q(a + h,b + k)\in \mathrm{int}D,\exists \theta (0 <   \theta <  1)$ ，使得

$$
f (a + h, b + k) - f (a, b) = f _ {x} (a + \theta h, b + \theta k) h + f _ {y} (a + \theta h, b + \theta k) k. \tag {8}
$$

证令 $\phi(t) = f(a + th, b + tk)$ , 它是定义在 $[0,1]$ 上的一元连续函数, 且在 $(0,1)$ 内可微. 根据一元函数中值定理, $\exists \theta (0 < \theta < 1)$ , 使得

$$
\phi (1) - \phi (0) = \phi^ {\prime} (\theta) \tag {9}
$$

其中

$$
\phi^ {\prime} (\theta) = f _ {x} (a + \theta h, b + \theta k) h + f _ {y} (a + \theta h, b + \theta k) k. \tag {10}
$$

由于 D 为凸区域, 因此 $(a + \theta h, b + \theta k) \in D$ , 根据 (9)、(10) 两式即得所要证明的 (8).

注 若 D 为严格凸区域, 即 $\forall P_{1}(x_{1},y_{1}), P_{2}(x_{2},y_{2})\in D, \forall\lambda(0<\lambda<1)$ , 都有

$$
P \left(x _ {1} + \lambda \left(x _ {2} - x _ {1}\right), y _ {1} + \lambda \left(y _ {2} - y _ {1}\right)\right) \in \text {   int   } D,
$$

则对 D 上连续、int D 内可微的函数 f，只要 $P, Q \in D$ ，也存在 $\theta \in (0,1)$ ，使 (8) 式成立.

例如, $f$ 在闭圆域 $D$ 上连续, 在 $\operatorname{int} D$ 内可微, 则必有 (8) 式成立.

公式（8）也称为二元函数（在凸域上）的中值公式.

注 若 D 为严格凸区域, 即 $\forall P_{1}(x_{1},y_{1}), P_{2}(x_{2},y_{2})\in D, \forall\lambda(0<\lambda<1)$ , 都有

$$
P \left(x _ {1} + \lambda \left(x _ {2} - x _ {1}\right), y _ {1} + \lambda \left(y _ {2} - y _ {1}\right)\right) \in \text { int } D,
$$

则对 $D$ 上连续、int $D$ 内可微的函数 $f$ , 只要 $P, Q \in D$ , 也存在 $\theta \in (0,1)$ , 使 (8) 式成立. 例如, $f$ 在闭圆域 $D$ 上连续, 在 int $D$ 内可微, 则必有 (8) 式成立.

公式 (8) 也称为二元函数（在凸域上）的中值公式.

它与定理 17.3 的中值公式 (12)

$$
\begin{array}{l} f \left(x _ {0} + h, y _ {0} + k\right) - f \left(x _ {0}, y _ {0}\right) = f _ {x} \left(x _ {0} + \theta_ {1} h, y _ {0}\right) h + f _ {y} \left(x _ {0}, y _ {0} + \theta_ {2} k\right) k, \\ 0 <   \theta_ {1}, \theta_ {2} <   1 \\ \end{array}
$$

相比较, 差别在于这里的中值点 $(a + \theta h, b + \theta k)$ 是在连线 $PQ$ 上, 而在定理 17.3 中的 $\theta_1, \theta_2$ 可以不相等.

推论

若函数 $f$ 在区域 $D$ 上存在偏导数，且

$$
f _ {x} = f _ {y} = 0
$$

则 f 在区域 D 上为常量函数.

请读者作为练习自行证明此推论.

它与定理 17.3 的中值公式 (12)

$$
\begin{array}{l} f \left(x _ {0} + h, y _ {0} + k\right) - f \left(x _ {0}, y _ {0}\right) = f _ {x} \left(x _ {0} + \theta_ {1} h, y _ {0}\right) h + f _ {y} \left(x _ {0}, y _ {0} + \theta_ {2} k\right) k, \\ 0 <   \theta_ {1}, \theta_ {2} <   1 \\ \end{array}
$$

相比较, 差别在于这里的中值点 $(a + \theta h, b + \theta k)$ 是在连线 $PQ$ 上, 而在定理 17.3 中的 $\theta_1, \theta_2$ 可以不相等.

# 推论

若函数 $f$ 在区域 $D$ 上存在偏导数，且

$$
f _ {x} = f _ {y} = 0
$$

则 f 在区域 D 上为常量函数.

请读者作为练习自行证明此推论.

# 例 $^{*}$ 4

对 $f(x,y) = \frac{1}{\sqrt{x^2 - 2xy + 1}}$ 应用微分中值定理，证明存在某个 $\theta (0 <   \theta <  1)$ ，使得

$$
1 - \sqrt {2} = \sqrt {2} (1 - 3 \theta) \left(1 - 2 \theta + 3 \theta^ {2}\right) ^ {- 3 / 2}.
$$

分析 将上式改写成

$$
{\frac {1 - \sqrt {2}}{\sqrt {2}}} = (1 - 3 \theta) (1 - 2 \theta + 3 \theta^ {2}) ^ {- 3 / 2}
$$

左边恰好是 $f(1,0) - f(0,1) = \frac{1}{\sqrt{2}} - 1$ ，故应在两点 $P_{1}(1,0)$ 与 $P_{2}(0,1)$ 之间应用微分中值定理.

证首先, 当 $x^{2} + y^{2} \leq 1$ 时, 有 $x^{2} - 2xy + 1 > 0$ .

$$
f _ {x} = - \frac {x - y}{(x ^ {2} - 2 x y + 1) ^ {3 / 2}}, f _ {y} = \frac {x}{(x ^ {2} - 2 x y + 1) ^ {3 / 2}}.
$$

易知 $f_{x}$ 与 $f_{y}$ 在凸闭域 $D = \{(x,y)\mid x^{2} + y^{2}\leq 1\}$ 上连续， $P_{1},P_{2}\in D$ 。由中值定理， $\exists \theta (0 < \theta < 1)$ ，使得

$$
\begin{array}{l} \frac {1}{\sqrt {2}} - 1 = f (1, 0) - f (0, 1) \\ = f _ {x} (0 + \theta , 1 - \theta) \cdot 1 + f _ {y} (0 + \theta , 1 - \theta) \cdot (- 1) \\ = - \frac {\theta - (1 - \theta)}{\left[ \theta^ {2} - 2 \theta (1 - \theta) + 1 \right] ^ {3 / 2}} \cdot 1 + \frac {\theta}{\left[ \theta^ {2} - 2 \theta (1 - \theta) + 1 \right] ^ {3 / 2}} \cdot (- 1) \\ = (1 - 3 \theta) \left(1 - 2 \theta + 3 \theta^ {2}\right) ^ {- 3 / 2}. \\ \end{array}
$$

# 定理 (定理 17.9 (泰勒定理))

若 $f$ 在点 $P_0(x_0, y_0)$ 的某邻域 $U(P_0)$ 内有直到 $n + 1$ 阶的连续偏导数，则对 $U(P_0)$ 内任一点 $(x_0 + h, y_0 + k), \exists \theta \in (0, 1)$ ，使得

$$
\begin{array}{l} f \left(x _ {0} + h, y _ {0} + k\right) = f \left(x _ {0}, y _ {0}\right) + \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) f \left(x _ {0}, y _ {0}\right) \\ + \frac {1}{2 !} \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {2} f \left(x _ {0}, y _ {0}\right) + \dots + \frac {1}{n !} \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {n} f \left(x _ {0}, y _ {0}\right) + R _ {n} \tag {11} \\ \end{array}
$$

其中

$$
\begin{array}{l} R _ {n} = \frac {1}{(n + 1) !} \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {n + 1} f \left(x _ {0} + \theta h, y _ {0} + \theta k\right), \\ \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {m} f (x _ {0}, y _ {0}) = \sum_ {i = 0} ^ {m} \mathrm{C} _ {m} ^ {i} \frac {\partial^ {m}}{\partial x ^ {i} \partial y ^ {m - i}} f (x _ {0}, y _ {0}) h ^ {i} k ^ {m - i} \\ (m = 1, 2, \dots , n), \\ \end{array}
$$

证 类似于定理 17.8 (中值定理) 的证明, 先引入辅助函数

$$
\phi (t) = f \left(x _ {0} + t h, y _ {0} + t k\right).
$$

由假设, $\phi(t)$ 在 $[0,1]$ 上满足一元函数泰勒公式的条件, 于是有

$$
\begin{array}{l} \phi (1) = \phi (0) + \frac {\phi^ {\prime} (0)}{1 !} + \frac {\phi^ {\prime \prime} (0)}{2 !} + \dots \\ + \frac {\phi^ {(n)} (0)}{n !} + \frac {\phi^ {(n + 1)} (\theta)}{(n + 1) !} \quad (0 <   \theta <   1). \\ \end{array}
$$

应用复合求导法则, 可求得 $\phi(t)$ 的各阶导数如下:

$$
\phi^ {(m)} (t) = \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {m} f \left(x _ {0} + t h, y _ {0} + t k\right) \quad (m = 0, 1, \dots , n + 1), \tag {13}
$$

$$
\phi^ {(m)} (0) = \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {m} f \left(x _ {0}, y _ {0}\right) (m = 0, 1, \dots , n)
$$

$$
\phi^ {(n + 1)} (\theta) = \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {n + 1} f (x _ {0} + \theta h, y _ {0} + \theta k). \tag {14}
$$

将 (13), (14) 两式代入 (12) 式, 就得到所求之泰勒公式 (11).

注 1 前面的中值公式 (8) 正是泰勒公式 (11) 在 n = 0 时的特殊情形.

注2若在(11)式中只要求 $R_{n} = \pmb{o}(\rho^{n})\left(\rho = \sqrt{h^{2} + k^{2}}\right)$ ，则仅需 $\pmb{f}$ 在 $U(P_0)$ 内存在 $\pmb{n}$ 阶的连续偏导数即可，此时的 $n$ 阶泰勒公式可写作

$$
f \left(x _ {0} + h, y _ {0} + k\right) = \sum_ {p = 0} ^ {n} \frac {1}{p !} \left(h \frac {\partial}{\partial x} + k \frac {\partial}{\partial y}\right) ^ {p} f \left(x _ {0}, y _ {0}\right) + o \left(\rho^ {n}\right). \tag {15}
$$

# 例 (5)

求 $f(x,y) = x^{y}$ 在点 (1,4) 的泰勒公式 (到二阶为止), 并用它计算 $1.08^{3.96}$ .

解 由于 $x_0 = 1, y_0 = 4, n = 2$ , 因此有

$$
\begin{array}{l} f (x, y) = x ^ {y}, \quad f (1, 4) = 1, \\ f _ {x} (x, y) = y x ^ {y - 1}, \quad f _ {x} (1, 4) = 4, \\ f _ {y} (x, y) = x ^ {y} \ln x, \quad f _ {y} (1, 4) = 0, \\ f _ {x ^ {2}} (x, y) = y (y - 1) x ^ {y - 2}, \quad f _ {x ^ {2}} (1, 4) = 1 2, \\ f _ {x y} (x, y) = x ^ {y - 1} + y x ^ {y - 1} \ln x, \quad f _ {x y} (1, 4) = 1, \\ f _ {y ^ {2}} (x, y) = x ^ {y} (\ln x) ^ {2}, \quad f _ {y ^ {2}} (1, 4) = 0. \\ \end{array}
$$

将它们代入泰勒公式 (15), 即有

$$
x ^ {y} = 1 + 4 (x - 1) + 6 (x - 1) ^ {2} + (x - 1) (y - 4) + o \left(\rho^ {2}\right).
$$

若略去余项，并让 $x = 1.08, y = 3.96$ ，则有

$$
\begin{array}{l} 1. 0 8 ^ {3. 9 6} \approx 1 + 4 \times 0. 0 8 + 6 \times 0. 0 8 ^ {2} - 0. 0 8 \times 0. 0 4 \\ = 1. 3 5 5 2. \\ \end{array}
$$

与 §1 例 7 的结果 (1.32) 相比较, 这是更接近于精确值 (1.356307...) 的近似值.
事实上，§1 中的微分近似相当于现在的一阶泰勒公式.

# 极值问题

多元函数的极值问题是多元函数微分学的重要应用, 这里仍以二元函数为例进行讨论.

# 定义

设 $f(x,y)$ 在点 $P_{0}(x_{0},y_{0})$ 的某邻域 $U(P_{0})$ 内有定义.

若 $\forall P(x,y)\in U(P_0)$ ，满足 $f(P)\leq f(P_0)$ （或 $f(P)\geq f(P_0))$ ，则称 $f$ 在点 $P_0$ 取得极大(或极小）值，点 $P_0$ 称为 $f$ 的极大（或极小）值点.

极大值、极小值统称极值；极大值点、极小值点统称极值点.

注意 这里讨论的极值点只限于定义域的内点.

# 例 (6)

设 $f(x,y)=2x^{2}+y^{2}, g(x,y)=\sqrt{1-x^{2}-y^{2}}, h(x,y)=xy.$

由定义知道, 原点 $(0,0)$ 是 f 的极小值点, 是 g 的极大值点, 但不是 h 的极值点.

这是因为 $\forall(x,y)$ ，恒有 $f(x,y)\geq f(0,0)=0;$

又 $\forall(x,y)\in\{(x,y)\mid x^{2}+y^{2}\leq1\}$ ，恒有 $g(x,y)\leq g(0,0)=1;$

对于 $h$ , 在原点的任意小邻域内, 既含有使 $h(x,y) > 0$ 的点 (I、III 象限), 又含有使 $h(x,y) < 0$ 的点 (II、IV 象限), 所以 $h(0,0) = 0$ 既不是极大值也不是极小值.

$(z = xy \text{ 的图像是一马鞍面, } (0, 0, 0) \text{ 为其鞍点}).$

注 由定义可见, 若 $f$ 在点 $(x_0, y_0)$ 取极值, 则当固定 $y = y_0$ 时, 一元函数 $f(x, y_0)$ 必定在 $x = x_0$ 取相同极值; $f(x_0, y)$ 必定在 $y = y_0$ 也取相同极值.

于是，得到二元函数取极值的必要条件如下：

# 定理（定理 17.10（极值的必要条件））

若函数 $f(x,y)$ 在点 $P_0(x_0,y_0)$ 存在偏导数，且在 $P_0$ 取得极值，则必有

$$
f _ {x} \left(x _ {0}, y _ {0}\right) = f _ {y} \left(x _ {0}, y _ {0}\right) = 0. \tag {16}
$$

若函数 f 在点 $P_{0}$ 满足 (16)，则称点 $P_{0}$ 为 f 的稳定点.

上述定理指出：偏导数存在时，极值点必是稳定点.

但要注意: 稳定点并不都是极值点.

在例6中之所以只讨论原点，就是因为原点是那三个函数的惟一稳定点；而对于函数 $h$ ，原点虽为其稳定点，但却不是它的极值点.

与一元函数的情形相同, 多元函数在偏导数不存在的点处也可能取得极值.

例如 $f(x, y) = \sqrt{x^2 + y^2}$ 在原点没有偏导数，但 $f(0, 0) = 0$ 显然是它的极小值.

为了讨论二元函数 $f$ 在点 $P_0(x_0, y_0)$ 取得极值的充分条件, 我们假定 $f$ 具有二阶连续偏导数, 并记

$$
H _ {f} \left(P _ {0}\right) = \left[ \begin{array}{l l} f _ {x x} \left(P _ {0}\right) & f _ {x y} \left(P _ {0}\right) \\ f _ {y x} \left(P _ {0}\right) & f _ {y y} \left(P _ {0}\right) \end{array} \right] = \left[ \begin{array}{l l} f _ {x x} & f _ {x y} \\ f _ {y x} & f _ {y y} \end{array} \right] _ {P _ {0}}, \tag {17}
$$

称为 f 在点 $P_{0}$ 的黑赛 (Hesse) 矩阵.

设 $f(x,y)$ 在点 $P_0$ 的某领域 $U(P_0)$ 内具有二阶连续偏导数, 且 $P_0$ 为 $f$ 的稳定点, 则有如下结论:

$$
\left. \begin{array}{l} H _ {f} \left(P _ {0}\right) \text {为正定矩阵} \Rightarrow f \left(P _ {0}\right) \text {为极小值}, \\ H _ {f} \left(P _ {0}\right) \text {为负定矩阵} \Rightarrow f \left(P _ {0}\right) \text {为极大值}, \\ H _ {f} \left(P _ {0}\right) \text {为不定矩阵} \Rightarrow f \left(P _ {0}\right) \text {不是极值}. \end{array} \right\} \tag {18}
$$

证 由 f 在 $P_{0}$ 的二阶泰勒公式，并注意到条件，于是有

$$
\begin{array}{l} f (x, y) - f \left(x _ {0}, y _ {0}\right) = f \left(x _ {0} + \Delta x, y _ {0} + \Delta y\right) - f \left(x _ {0}, y _ {0}\right) \\ = \frac {1}{2} (\Delta x, \Delta y) H _ {f} (P _ {0}) (\Delta x, \Delta y) ^ {\mathrm{T}} + o (\Delta x ^ {2} + \Delta y ^ {2}). \\ \end{array}
$$

首先证明：当 $H_{f}(P_{0})$ 正定时， $f$ 在点 $P_{0}$ 取得极小值。这是因为，此时对任何 $(\Delta x, \Delta y) \neq (0, 0)$ ，恒使二次型

$$
Q (\Delta x, \Delta y) = (\Delta x, \Delta y) H _ {f} (P _ {0}) (\Delta x, \Delta y) ^ {\mathrm{T}} > 0.
$$

现考察关于 $(u,v) = \left(\frac{\Delta x}{\sqrt{\Delta x^2 + \Delta y^2}},\frac{\Delta y}{\sqrt{\Delta x^2 + \Delta y^2}}\right)$ 的连续函数（仍为一正定二次型）

$$
Q (u, v) = \frac {Q (\Delta x , \Delta y)}{\Delta x ^ {2} + \Delta y ^ {2}} = (u, v) H _ {f} \left(P _ {0}\right) (u, v) ^ {\mathrm{T}}
$$

由于 $(u,v)$ 恒满足 $u^{2}+v^{2}=1$ ，因此 $Q(u,v)$ 在此有界闭域上存在最小值2q>0，于是有

$$
Q (\Delta x, \Delta y) \geq 2 q \left(\Delta x ^ {2} + \Delta y ^ {2}\right)
$$

从而只要 $U(P_{0})$ 充分小, 且 $(x,y)\in U(P_{0})$ , 就有

$$
\begin{array}{l} f (x, y) - f \left(x _ {0}, y _ {0}\right) \geq q \left(\Delta x ^ {2} + \Delta y ^ {2}\right) + o \left(\Delta x ^ {2} + \Delta y ^ {2}\right) \\ = \left(\Delta x ^ {2} + \Delta y ^ {2}\right) \cdot [ q + o (1) ] \geq 0, \\ \end{array}
$$

即 f 在点 $(x_{0}, y_{0})$ 取得极小值.

同理可证: 当 $H_{f}(P_{0})$ 负定时, f 在点 $(x_{0}, y_{0})$ 取得极大值.

最后证明: 当 $H_{f}(P_{0})$ 为不定矩阵时, f 在点 $P_{0}$ 不取极值.

这是因为，倘若 f 取极值（设为极大值），则沿着过 $p_{0}$ 的任何直线

$$
x = x _ {0} + t \Delta x, y = y _ {0} + t \Delta y,
$$

$f(x,y) = f(x_0 + t\Delta x,y_0 + t\Delta y) = \varphi (t)$ 在 $t = 0$ 亦取极大值.

由一元函数取极值的充分条件, $\varphi''(0) > 0$ 是不可能的 (否则 $\varphi$ 在 $t = 0$ 将取极小值), 故只能 $\varphi''(0) \leq 0$ . 而

$$
\begin{array}{l} \varphi^ {\prime} (t) = f _ {x} \Delta x + f _ {y} \Delta y, \\ \varphi^ {\prime \prime} (t) = f _ {x x} \Delta x ^ {2} + 2 f _ {x y} \Delta x \Delta y + f _ {y y} \Delta y ^ {2}, \\ \varphi^ {\prime \prime} (0) = (\Delta x, \Delta y) H _ {f} \left(P _ {0}\right) (\Delta x, \Delta y) ^ {\mathrm{T}}, \\ \end{array}
$$

这表明 $H_{f}(P_{0})$ 必须是负半定的．同理，倘若 $f$ 取极小值，则将导致 $H_{f}(P_{0})$ 必须是正半定的．也就是说，当 $f$ 在 $P_{0}$ 取得极值时， $H_{f}(P_{0})$ 必须是正半定的或负半定的，这与假设相矛盾.

根据对称矩阵的定号性与其主子行列式之间的关系, 定理 17.11 又可写成如下比较实用的形式: 若 $f$ 如定理 17.11 所设, 则有如下结论:

(i) 当 $f_{xx}(P_0) > 0, (f_{xx}f_{yy} - f_{xy}^2)(P_0) > 0$ 时， $f$ 在 $P_0$ 取得极小值；  
(ii) 当 $f_{xx}(P_0) < 0, (f_{xx}f_{yy} - f_{xy}^2)(P_0) > 0$ 时， $f$ 在 $P_0$ 取得极大值；  
(iii) 当 $\left(f_{xx}f_{yy}-f_{xy}^{2}\right)\left(P_{0}\right)<0$ 时, f 在 $P_{0}$ 不取极值;  
(iv) 当 $\left(f_{xx}f_{yy}-f_{xy}^{2}\right)\left(P_{0}\right)=0$ 时, 不能肯定 f 在 $P_{0}$ 是否取得极值.

# 例 (7)

求 $f(x,y) = x^{2} + 5y^{2} - 6x + 10y + 6$ 的极值.

解 由方程组

$$
\left\{ \begin{array}{l} f _ {x} = 2 x - 6 = 0, \\ f _ {y} = 1 0 y + 1 0 = 0 \end{array} \right.
$$

解出 f 的稳定点 $P_{0}(3,-1)$ . 因为

$$
f _ {x x} \left(P _ {0}\right) = 2 > 0, f _ {x y} \left(P _ {0}\right) = 0,
$$

$$
f _ {y y} \left(P _ {0}\right) = 1 0, \quad \left(f _ {x x} f _ {y y} - f _ {x y} ^ {2}\right) \left(P _ {0}\right) = 2 0 > 0,
$$

因此 $f$ 在 $P_0$ 取得极小值 $f(3, -1) = -8$ . 又因 $f$ 处处存在偏导数, 故 $P_0(3, -1)$ 为 $f$ 的惟一极值点.

# 例 (8)

讨论 $f(x,y)=x^{2}+xy$ 是否存在极值.

解 由 $f_x = 2x + y = 0, f_y = x = 0$ 得原点为稳定点. 因 $\left(f_{xx}f_{yy} - f_{xy}^2\right)|_{(0,0)} = -1 < 0$ , 故原点不是 $f$ 的极值点. 又因 $f$ 处处可微, 所以 $f$ 没有极值点.

# 例 (9)

讨论 $f(x,y)=(y-x^{2})(y-2x^{2})$ 在原点是否取得极值?

解 容易验证原点是 f 的稳定点, 且

$$
\left. \left(f _ {x x} f _ {y y} - f _ {x y} ^ {2}\right) \right| _ {(0, 0)} = 0,
$$

故用定理 17.11 无法判断 f 在原点是否取得极值.

但因为在原点的任意小邻域内, 当 $x^{2} < y < 2x^{2}$ 时 $f(x,y) < 0$ , 而当 $y > 2x^{2}$ 或 $y < x^{2}$ 时 $f(x,y) > 0$ , 所以 $f(0,0) = 0$ 不是极值 (参见图17-7).

![](images/279421e2551f51c5620f02daeace8553476de5fde0cdfcbdde0b7afbeff4c8c5.jpg)

<details>
<summary>text_image</summary>

y = 2x²
y = x²
O
x
</details>

图17-7

想求出函数在有界闭域上的最大值和最小值, 方法与一元函数问题一样: 需先求出在该区域上所有稳定点、无偏导数点处的函数值, 还有在区域边界上的这类特殊值; 然后比较这些值, 其中最大 (小) 者即为问题所求的最大 (小) 值.

# 例 (10)

证明: 圆的所有外切三角形中, 以正三角形的面积为最小.

证 设圆的半径为 $a$ ，任一外切三角形为 $ABC$ ，三切点处半径相夹的中心角分别为 $\alpha, \beta, \gamma$ ，其中 $\gamma = 2\pi - \alpha - \beta$ 。易知 $\triangle ABC$ 的面积表达式为

$$
\begin{array}{l} S = a ^ {2} \left(\tan {\frac {\alpha}{2}} + \tan {\frac {\beta}{2}} + \tan {\frac {\gamma}{2}}\right) \\ = a ^ {2} \left(\tan {\frac {\alpha}{2}} + \tan {\frac {\beta}{2}} - \tan {\frac {a + \beta}{2}}\right) \\ \end{array}
$$

![](images/465cfc3c9a88ccc0580d8459b337616d6c6aa48b24ea70a3c49c63f8729a8dd8.jpg)

<details>
<summary>text_image</summary>

A
α
β γ
a
B C
</details>

图17-8

其中 $\alpha, \beta \in (\mathbf{0}, \pi)$ . 为求得稳定点，令

$$
\begin{array}{l} \boldsymbol {S} _ {\alpha} = \frac {1}{2} a ^ {2} \left(\sec^ {2} \frac {\alpha}{2} - \sec^ {2} \frac {\alpha + \beta}{2}\right) = 0, \\ \pmb {S} _ {\beta} = \frac {1}{2} \pmb {a} ^ {2} \left(\sec^ {2} \frac {\beta}{2} - \sec^ {2} \frac {\alpha + \beta}{2}\right) = 0. \\ \end{array}
$$

在定义域内，上述方程组仅有惟一解：

$$
\alpha = \beta = \frac {2 \pi}{3}, \gamma = 2 \pi - (\alpha + \beta) = \frac {2 \pi}{3}.
$$

为了应用定理 17.11, 求出在点 $(\alpha, \beta) = \left(\frac{2\pi}{3}, \frac{2\pi}{3}\right)$ 处的二阶偏导数:

$$
S _ {\alpha \alpha} = 4 \sqrt {3} a ^ {2}, S _ {\alpha \beta} = 2 \sqrt {3} a ^ {2}, S _ {\beta \beta} = 4 \sqrt {3} a ^ {2}.
$$

由于 $S_{\alpha \alpha} > 0, S_{\alpha \alpha} \cdot S_{\beta \beta} - S_{\alpha \beta}^2 = 36a^4 > 0$ ，因此 $S$ 在此稳定点处取得极小值。因为 $\alpha = \beta = \gamma$ ，面积函数 $S$ 在定义域中处处存在偏导数，而具体问题存在最小值，故外切三角形中以正三角形的面积为最小。

# 例 (\*11)

求函数 $f(x,y)=x^{3}+2x^{2}-2xy+y^{2}$ 的极值和在 $D=[-2,2]\times[-2,2]$ 上的最大、最小值.

解 (i) 求稳定点: 解方程组

$$
\left\{ \begin{array}{l l} f _ {x} (x, y) = 3 x ^ {2} + 4 x - 2 y = 0, \\ f _ {y} (x, y) = - 2 x + 2 y = 0, \end{array} \right.
$$

得稳定

点 $(0,0)$ 和 $(-2/3,-2/3)$ .

(ii) 求极值: 由于 $f(x,y)$ 的黑赛矩阵为

$$
H _ {f} (x, y) = \left[ \begin{array}{c c} 6 x + 4 & - 2 \\ - 2 & 2 \end{array} \right]
$$

并有 $H_{f}(\mathbf{0},0)=\left[\begin{array}{cc}4 & -2 \\ -2 & 2\end{array}\right]$ (正定),

![](images/acd2972032acf41f637d036e915a6002d8ef524f8c3b0d79f69cb2713310df07.jpg)

<details>
<summary>text_image</summary>

3D mathematical diagram showing a surface with labeled axes and points, including a red line, green lines, and numbered annotations.
</details>

$$
H _ {f} (- 2 / 3, - 2 / 3) = \left[ \begin{array}{c c} {{0}} & {{- 2}} \\ {{- 2}} & {{2}} \end{array} \right] \quad (\text {不定}),
$$

因此 $f(0,0)=0$ 为极小值， $f(-2/3,-2/3)$ 不是极值.

# (iii) 求在 $\partial D$ 上的特殊值:

当 x = -2 时,

$$
f (- 2, y) = 4 y + y ^ {2}, y \in [ - 2, 2 ],
$$

单调增, 算出两端值 $f(-2,-2)=-4$ , $f(-2,2)=12$ ;

当 x = 2 时，

$$
f (2, y) = 1 6 - 4 y + y ^ {2}, y \in [ - 2, 2 ],
$$

单调减, 算出两端值 $f(2,2)=12$ , $f(2,-2)=28$ ;

当 $y = -2$ 时，

$$
f (x, - 2) = x ^ {3} + 2 x ^ {2} + 4 x + 4, x \in [ - 2, 2 ],
$$

由

$$
\frac {d}{d x} f (x, - 2) = 3 x ^ {2} + 4 x + 4 = 3 \left(x + \frac {2}{3}\right) ^ {2} + \frac {8}{3} > 0,
$$

单调增, 算出两端值 $f(-2,-2)=-4$ , $f(2,-2)=28$ ;

当 y = 2 时,

$$
f (x, 2) = x ^ {3} + 2 x ^ {2} - 4 x + 4, x \in [ - 2, 2 ]
$$

由 $\frac{d}{dx} f(x,2) = 3x^2 +4x - 4 = 0$ ，得 $x_{1} = \frac{2}{3},x_{2} = -2$ ，算出 $f\left(\frac{2}{3},2\right) = \frac{68}{27}$ 与两端值 $f(\pm 2,2) = 12.$

(iv) 求在 $D$ 上的最大、小值: 将 (iii) 中五个特殊值与 $f(0,0) = 0$ , $f(-2/3, -2/3) = 4/27$ 相比较, 便得

$$
\begin{array}{l} \max _ {(x, y) \in D} f (x, y) = f (2, - 2) = 2 8, \\ \min _ {(x, y) \in D} f (x, y) = f (- 2, - 2) = - 4. \\ \end{array}
$$

注 本例中的 $f$ 在 $D$ 上虽然只有惟一极值, 且为极小值, 但它并不因此成为 $f$ 在 $D$ 上的最小值. 这一点与一元函数是不相同的, 务请读者注意!

这在曲面 $z = x^{3} + 2x^{2} - 2xy + y^{2}$ 的图形中清晰地反映出来.

![](images/57da9ed650135ca92bc453058e394b8d779228350d55068eb13b6c3dd5867f6e.jpg)

<details>
<summary>surface_3d</summary>

| x    | y    | z    |
| ---- | ---- | ---- |
| -2   | 0    | 10   |
| -1   | 10   | 5    |
| 0    | 20   | 0    |
| 1    | 30   | -5   |
| 2    | 20   | -10  |
</details>

图17-9

例 12 (最小二乘法问题) 设通过观察或实验, 得到一列点 $(x_{i}, y_{i}), i = 1, 2, \cdots, n.$ 它们大体上在一条直线上, 即大体上可用直线方程来反映变量 x 与 y 之间的对应关系 (参见图 17-10).
现要确定一直线, 使得与这 n 个点的偏差平方之和为最小 ( 最小二乘方 ).

解如图设所求直线方程为

$$
y = a x + b,
$$

所测得的 n 个点为 $(x_{i}, y_{i}), i = 1, 2, \cdots, n.$ 现要确定 a, b, 使得 $f(a, b) = \sum_{i=1}^{n} (ax_{i} + b - y_{i})^{2}$ 为最小. 为此令

![](images/bcc51dc8548fcc0ac2408d0fa50e5ac13fcdcb04940916f393779862c1c08675.jpg)

<details>
<summary>text_image</summary>

y
y = ax + b
{ } ax_i + b - y_i
(xi, yi)
O
x
</details>

图17-10

把这组关于 a, b 的线性方程加以整理并求解，得

$$
\left\{ \begin{array}{l l} a \sum_ {i = 1} ^ {n} x _ {i} ^ {2} + b \sum_ {i = 1} ^ {n} x _ {i} = \sum_ {i = 1} ^ {n} x _ {i} y _ {i} \\ a \sum_ {i = 1} ^ {n} x _ {i} + b n = \sum_ {i = 1} ^ {n} y _ {i}; \end{array} \right.
$$

$$
\bar {a} = \frac {n \sum_ {i = 1} ^ {n} x _ {i} y _ {i} - (\sum_ {i = 1} ^ {n} x _ {i}) \cdot (\sum_ {i = 1} ^ {n} y _ {i})}{n \sum_ {i = 1} ^ {n} x _ {i} ^ {2} - (\sum_ {i = 1} ^ {n} x _ {i}) ^ {2}}
$$

$$
\bar {b} = \frac {\left(\sum_ {i = 1} ^ {n} x _ {i} ^ {2}\right) \cdot \left(\sum_ {i = 1} ^ {n} y _ {i}\right) - \left(\sum_ {i = 1} ^ {n} x _ {i} y _ {i}\right) \cdot \left(\sum_ {i = 1} ^ {n} x _ {i}\right)}{n \sum_ {i = 1} ^ {n} x _ {i} ^ {2} - \left(\sum_ {i = 1} ^ {n} x _ {i}\right) ^ {2}}
$$

为进一步确定稳定点 $(\bar{a}, \bar{b})$ 是极小值点，需要计算

$$
A = f _ {a a} = 2 \sum_ {i = 1} ^ {n} x _ {i} ^ {2} > 0, \quad B = f _ {a b} = 2 \sum_ {i = 1} ^ {n} x _ {i}, C = f _ {b b} = 2 n
$$

$$
D = A C - B ^ {2} = 4 n \sum_ {i = 1} ^ {n} x _ {i} ^ {2} - 4 \left(\sum_ {i = 1} ^ {n} x _ {i}\right) ^ {2} > 0.
$$

从而根据定理 17.11, $f(a,b)$ 在点 $(\bar{a},\bar{b})$ 取得极小值, 并由实际意义, 这极小值即为最小值.

# 作业

P. 145

1. 单  
7 单  
8 单

# 数学分析

2025-2026 (2)

18a

# 沈超敏

# 计算机科学与技术学院

# 第十八章 隐函数定理及其应用 §1 隐函数

隐函数是函数关系的另一种表现形式.

讨论隐函数的存在性、连续性与可微性，不仅是出于深刻了解这类函数本身的需要，同时又为后面研究隐函数组的存在性问题打好了基础.

① 隐函数概念  
② 隐函数存在性条件分析  
③ 隐函数定理  
④ 隐函数求导举例

# 隐函数概念

显函数：因变量可由自变量的某一分析式来表示的函数称为显函数．例如:

$$
y = 1 + \sin^ {3} x, z = \sqrt {x ^ {2} + y ^ {2}}.
$$

隐函数：自变量与因变量之间的关系是由某一个方程式所确定的函数，通常称为隐函数。例如：

$$
x ^ {2 / 3} + y ^ {2 / 3} = a ^ {2 / 3}, \quad x ^ {3} + y ^ {3} + z ^ {3} - 3 x y = 0
$$

设 $E\subset \mathbb{R}^2,F:E\to \mathbb{R}$ .对于方程

$$
F (x, y) = 0. \tag {1}
$$

若存在 $I, J \subset \mathbb{R}$ , 使得 $\forall x \in I$ , 有唯一确定的 $y \in J$ , 使得 $(x, y) \in E$ , 且满足方程 (1), 则称由方程 (1) 确定了一个定义在 $I$ , 值域含于 $J$ 的隐函数. 如果把此隐函数记为

$$
y = f (x), x \in I, y \in J,
$$

则成立恒等式

$$
F (x, f (x)) \equiv 0, x \in I
$$

注1隐函数一般不易化为显函数,也不一定需要化为显函数.上面把隐函数仍记为 $y = f(x)$ , 这与它能否用显函数表示无关.例: $x - y + \frac{1}{2}\sin y = 0$

注 2 不是任一方程 $F(x,y)=0$ 都能确定隐函数, 例如 $x^{2}+y^{2}+1=0$ 显然不能确定任何隐函数.

注3隐函数一般需要同时指出自变量与因变量的取值范围.例如由方程 $x^{2} + y^{2} = 1$ 可确定如下两个函数：

$$
y = f _ {1} (x) \left(= \sqrt {1 - x ^ {2}}\right), \quad x \in [ - 1, 1 ], y \in [ 0, 1 ];
$$

$$
y = f _ {2} (x) \left(= - \sqrt {1 - x ^ {2}}\right), x \in [ - 1, 1 ], y \in [ - 1, 0 ].
$$

注4 类似地可定义多元隐函数. 例如: 由方程 $F(x, y, z) = 0$ 确定的隐函数 $z = f(x, y)$ , 由方程 $F(x, y, z, u) = 0$ 确定的隐函数 $u = f(x, y, z)$ , 等等. 在 §2 还要讨论由多个方程确定隐函数组的问题.

# 隐函数存在条件分析

当函数 $F(x,y)$ 满足怎样一些条件时，由方程 (1) 能确定隐函数 $y=f(x)$ ?

并使该隐函数具有连续、可微等良好性质？

(a) 把上述 $y = f(x)$ 看作曲面 $z = F(x, y)$ 与坐标平面 $z = 0$ 的交线，故至少要求该交集非空，即 $\exists P_0(x_0, y_0)$ ，满足 $F(x_0, y_0) = 0$ , $y_0 = f(x_0)$ .  
(b) 为使 $y = f(x)$ 在 $x_{0}$ 连续, 故要求 $F(x, y)$ 在点 $P_{0}$ 连续是合理的.  
(c) 为使 $y = f(x)$ 在 $x_0$ 可导，即曲线 $y = f(x)$ 在点 $P_0$ 存在切线，而此切线是曲面 $z = F(x, y)$ 在点 $P_0$ 的切平面与 $z = 0$ 的交线，故应要求 $F(x, y)$ 在点 $P_0$ 可微，且 $(F_x(x_0, y_0), F_y(x_0, y_0)) \neq (0, 0)$ .  
(d) 在以上条件下, 通过复合求导数, 由 (1) 得到

$$
\left. \frac {\mathrm{d}}{\mathrm{d} x} F (x, f (x)) \right| _ {x = x _ {0}} = F _ {x} \left(x _ {0}, y _ {0}\right) + F _ {y} \left(x _ {0}, y _ {0}\right) f ^ {\prime} \left(x _ {0}\right) = 0,
$$

$$
\Rightarrow f ^ {\prime} \left(x _ {0}\right) = - \frac {F _ {x} \left(x _ {0} , y _ {0}\right)}{F _ {y} \left(x _ {0} , y _ {0}\right)}.
$$

由此可见, $F_{y}(x_{0},y_{0})\neq0$ 是一个重要条件.

# 隐函数存在条件 (c) 的直观理解

$$
\left(F _ {x} \left(x _ {0}, y _ {0}\right), F _ {y} \left(x _ {0}, y _ {0}\right)\right) \neq (0, 0)
$$

直观上，这表示在点 $P_{0}(x_{0},y_{0})$ 附近，函数 $F(x,y)$ 至少在某个方向上有一阶变化。

因此，零水平集

$$
F (x, y) = 0
$$

在 $P_{0}$ 附近不会退化成孤立点、交叉点或尖点，而是像一条正常曲线。

若

$$
F _ {x} (x _ {0}, y _ {0}) = 0, \qquad F _ {y} (x _ {0}, y _ {0}) = 0,
$$

则 F 在 $P_{0}$ 处的一阶变化完全消失。此时 $F(x,y)=0$ 的形状可能退化。

# 例 1: 孤立点

$$
F (x, y) = x ^ {2} + y ^ {2}.
$$

$$
x ^ {2} + y ^ {2} = 0
$$

只有一个解：

$$
(x, y) = (0, 0).
$$

这不是一条曲线，因此不能表示为

$$
y = f (x).
$$

# 例 2: 两条曲线交叉

$$
F (x, y) = y ^ {2} - x ^ {2}.
$$

于是

$$
F (x, y) = 0
$$

等价于

$$
y ^ {2} - x ^ {2} = 0,
$$

即

$$
(y - x) (y + x) = 0.
$$

所以零水平集为

$$
y = x \quad {\text {或}} \quad y = - x.
$$

在 $(0,0)$ 附近，一个 $x$ 对应两个 $y$ ，因此不能唯一确定一个函数

$$
y = f (x).
$$

$\left(F_{x}(x_{0},y_{0}),F_{y}(x_{0},y_{0})\right)\neq(0,0)$ 的几何意义

$$
\nabla F (x _ {0}, y _ {0}) = \left(F _ {x} (x _ {0}, y _ {0}), F _ {y} (x _ {0}, y _ {0})\right)
$$

是曲线

$$
F (x, y) = 0
$$

在点 $P_{0}$ 处的法向量。

若

$$
\nabla F (x _ {0}, y _ {0}) \neq 0,
$$

则该点处有明确的法线，从而有明确的切线。

因此，零水平集在该点附近是一条光滑曲线。

梯度不为零 $\Longrightarrow$ 零水平集局部像一条正常曲线

为什么还要要求 $F_{y}(x_{0}, y_{0}) \neq 0$ ?

$$
(F _ {x}, F _ {y}) \neq (0, 0)
$$

只能保证零水平集是一条正常曲线。

但要由

$$
F (x, y) = 0
$$

确定

$$
y = f (x),
$$

还需要这条曲线不是竖直的。

由复合函数求导：

$$
\frac {d}{d x} F (x, f (x)) = F _ {x} (x _ {0}, y _ {0}) + F _ {y} (x _ {0}, y _ {0}) f ^ {\prime} (x _ {0}) = 0.
$$

因此 $f'(x_{0}) = -\frac{F_{x}(x_{0}, y_{0})}{F_{y}(x_{0}, y_{0})}$ . 所以必须有

$$
F _ {y} (x _ {0}, y _ {0}) \neq 0.
$$

# 隐函数定理

# 定理 (18.1 隐函数存在唯一性定理)

设 $F(x,y) = 0$ 中的 $F(x,y)$ 满足：

(i) 在以 $P_0(x_0, y_0)$ 为内点的某区域 $D \subset \mathbb{R}^2$ 上连续;  
(ii) $F(x_{0}, y_{0}) = 0$ (初始条件);   
(iii) 在 $D$ 内存在连续的偏导数 $F_{y}(x,y)$ ;  
(iv) $F_{y}(x_{0},y_{0})\neq0.$

则：

$1^{\circ}$ 存在某邻域 $U(P_0)\subset D$ ，在 $U(P_0)$ 上 $F(x,y) = 0$ 惟一地确定了一个隐函数

$$
y = f (x), \quad x \in (x _ {0} - \alpha , x _ {0} + \alpha)
$$

它满足: $f(x_{0}) = y_{0}$ ，且当 $x \in (x_{0} - \alpha, x_{0} + \alpha)$ 时，使得

$$
(x, f (x)) \in U \left(P _ {0}\right), \quad F (x, f (x)) \equiv 0;
$$

$2^{\circ}f(x)$ 在 $(x_{0}-\alpha,x_{0}+\alpha)$ 上连续.

# 证明.

# 首先证明隐函数的存在与惟一性

# 证明过程归结起来有以下四个步骤

![](images/8c9ddafb9ff7e824df55eca0b433c37dfc1ba80a1164a7c8be98582171aa8548.jpg)

<details>
<summary>text_image</summary>

y
y₀ +β
y₀
y₀ -β
O x₀-β x₀ x₀+β x
</details>

(a) 一点正,一片正

![](images/3824154e3bd4ff31bbecf294d3b6eec266fb12eab8d911d82f3d890e0e58b114.jpg)

<details>
<summary>text_image</summary>

y
y₀ +β
y₀
0
y₀ -β
O x₀-β x₀ x₀+β x
</details>

(b) 正、负上下分

![](images/edc30c9ed6b23a998a4699a7ab26d9337d2d7192ab99d96a1ec0d017db380d9e.jpg)

<details>
<summary>text_image</summary>

y
y₀+β
y₀
y₀-β
O
x₀-α
x₀
x₀+α
x
</details>

(c) 同号两边伸

![](images/77a213986edc506aea4cd7e6131f2e359688e435b91fe6e752d47d67f7a1e93c.jpg)

<details>
<summary>text_image</summary>

y
y₀+β
U(P₀)
y₀
y₀-β
O
x₀-α
x₀
x₀+α
x
y=f(x)
</details>

(d) 利用介值性

证明.

(a) $F_{y}(x,y)$ “一点正, 一片正”

由条件 (iv) $F_{y}(x_{0},y_{0})\neq 0$ ，不妨设

$$
F _ {y} \left(x _ {0}, y _ {0}\right) > 0.
$$

因为 $F_{y}(x,y)$ 连续, 所以根据保号性, $\exists\beta>0$ , 使得

$$
F _ {y} (x, y) > 0, \quad (x, y) \in S,
$$

其中 $S = [x_{0} - \beta, x_{0} + \beta] \times [y_{0} - \beta, y_{0} + \beta] \subset D.$

# 证明（续）.

(b) $F(x, y)$ “正、负上下分”

因 $F_{y}(x,y) > 0,(x,y)\in S$ ，故 $\forall x\in [x_0 - \beta ,x_0 + \beta ]$ ，把 $F(x,y)$ 看作 $y$ 的函数时，它在 $[y_0 - \beta ,y_0 + \beta ]$ 上严格增，且连续（据条件(i)).

特别对于函数 $F(x_{0},y)$ ，由条件 $F(x_{0},y_{0})=0$ 可知

$$
F \left(x _ {0}, y _ {0} + \beta\right) > 0,
$$

$$
F \left(x _ {0}, y _ {0} - \beta\right) <   0.
$$

# 证明（续）.

(c) $F(x,y)$ “同号两边伸”

因为 $F(x,y_{0}-\beta)$ , $F(x,y_{0}+\beta)$ 关于 x 连续, 故由 (b) 的结论, 根据保号性, $\exists\alpha(0<\alpha\leq\beta)$ , 使得

$$
\begin{array}{l} F \left(x, y _ {0} + \beta\right) > 0, \\ F \left(x, y _ {0} - \beta\right) <   0, \\ x \in (x _ {0} - \alpha , x _ {0} + \alpha). \\ \end{array}
$$

# 证明（续）.

# (d) “利用介值性”

$\forall \hat{x} \in (x_0 - \alpha, x_0 + \alpha)$ , 因 $F(\hat{x}, y)$ 关于 $y$ 连续, 且严格增, 故由 (c) 的结论, 依据介值性定理, 存在惟一的 $\hat{y} \in (y_0 - \beta, y_0 + \beta)$ , 满足 $F(\hat{x}, \hat{y}) = 0$ .

由 $\hat{x}$ 的任意性, 这就证得存在惟一的隐函数:

$$
\begin{array}{l} y = f (x), \\ \left\{ \begin{array}{l} x \in I = (x _ {0} - \alpha , x _ {0} + \alpha), \\ y \in J = (y _ {0} - \beta , y _ {0} + \beta). \end{array} \right. \\ \end{array}
$$

若记 $U(P_{0}) = I \times J$ ，则定理结论 $1^{\circ}$ 得证.

![](images/b72e2f4993a8a19098c460941dac196f9ea828f56ebf493d2b98e469f0579f1e.jpg)

<details>
<summary>text_image</summary>

y
y₀+β
U(P₀)
y₀
y= f(x)
y₀-β
O
x-α
x₀
x+α
x
</details>

# 证明（续）.

# 下面再来证明上述隐函数的连续性:

即 $\forall\bar{x}\in(x_{0}-\alpha,x_{0}+\alpha)$ ，欲证上述 $f(x)$ 在 $\bar{x}$ 连续.

如图 18-2 所示, $\forall\varepsilon>0$ , 取 $\varepsilon$ 足够小, 使得 $y_{0}-\beta\leq\bar{y}-\varepsilon<\bar{y}+\varepsilon\leq y_{0}+\beta$ , 其中 $\bar{y}=f(\bar{x})$ .

由前面 $F_{y} \neq 0$ 时的假设， $F_{y} > 0$ ，i.e., $F(x, y)$ 对 y 严格增，而

$$
F (\bar {x}, \bar {y}) = 0,
$$

推知

$$
F (\bar {x}, \bar {y} - \varepsilon) <   0, \quad F (\bar {x}, \bar {y} + \varepsilon) > 0
$$

![](images/18595b65f8fc71280731e8ada3d4241751040da8cdb9a804b8ccd62cb7f69885.jpg)

<details>
<summary>text_image</summary>

y
y0+β
ȳ+ε
ȳ
P0
ȳ-ε
y0-β
O
x̄-δ  x̄  x̄+δ
x
</details>

图18-2

类似于前面 (c)“同号两边伸”， $\exists \delta > 0$ 使得

$$
\left(\bar {x} - \delta , \bar {x} + \delta\right) \subset \left(x _ {0} - \alpha , x _ {0} + \alpha\right),
$$

且当 $x \in (x - \delta, x + \delta)$ 时, 有

$$
F (x, \bar {y} - \varepsilon) <   0, \quad F (x, \bar {y} + \varepsilon) > 0.
$$

类似于前面 (d), 由于隐函数惟一, 故有

$$
\bar {y} - \varepsilon <   f (x) <   \bar {y} + \varepsilon , \quad x \in (\bar {x} - \delta , \bar {x} + \delta),
$$

因此 $f(x)$ 在 x 连续.

由 $\bar{x}$ 的任意性, 便证得 $f(x)$ 在 $(x_{0}-\alpha, x_{0}+\alpha)$ 上处处连续.

注 1 定理 18.1 的条件 (i)，即 “在以 $P_{0}(x_{0},y_{0})$ 为内点的某区域 $D \subset R^{2}$ 上连续”，(iv) 即 “ $F_{y}(x_{0},y_{0}) \neq 0$ ” 仅是充分条件，

如: (1) $F(x, y) = y^3 - x^3 = 0$ , 其 $F_y(0, 0) = 0$ , 在点 $(0, 0)$ 虽不满足条件 (iv), 但仍能确定惟一的隐函数 $y = x$ .

(2) $F(x, y) = (x^2 + y^2)^2 - x^2 + y^2 = 0$ (双纽线), 在点 (0, 0) 同样不满足条件 (iv); 如图 18-3 所示, 在该点无论多么小的邻域内, 确实图 18-3 不能确定惟一的隐函数.

![](images/db671b029e2ab0ec34e921511cb0f871d41d4097111b60adb3080a8fe5ba48f3.jpg)

<details>
<summary>text_image</summary>

-1
O
1
x
y
</details>

图18-3

注2条件(iii)、(iv)在证明中只是用来保证在邻域 $U(P_0)$ 内 $F(x,y)$ 关于 $y$ 为严格单调.之所以采用这两个较强的条件，一则是使用时便于检验，二则是在后面的定理18.2中它们还将起到实质性的作用.

注 3 定理 18.1 是一个局部性的隐函数存在定理.

例如，从以上双纽线图形看出：除了 $(0,0),(1,0),(-1,0)$ 三点以外，曲线上其余各点处都存在局部隐函数 $y = f(x)$ （这不难用定理18.1加以检验，见后面第四段的例1）.

注 4 在方程 $F(x,y)=0$ 中, x 与 y 的地位是平等的. 当条件 (iii)、(iv) 改为 “ $F_{x}(x,y)$ 连续, 且 $F_{x}(x_{0},y_{0})\neq0$ ” 时, 将存在局部的连续隐函数 $x=g(y)$ .

# 定理 (18.2 隐函数可微性定理)

设函数 $F(x,y)$ 满足定理18.1中的条件 $(i)\sim (iv)$ ，在 $D$ 内还存在连续 $F_{x}(x,y)$ .则由方程 $F(x,y) = 0$ 所确定的隐函数 $y = f(x)$ 在 $I$ 内有连续的导函数，且

$$
f ^ {\prime} (x) = - \frac {F _ {x} (x , y)}{F _ {y} (x , y)}, (x, y) \in I \times J. \tag {2}
$$

证明.

设 $x, x + \Delta x \in I$ ，则

$$
y = f (x), \quad y + \Delta y = f (x + \Delta x) \in J.
$$

由条件易知 F 可微, 并有

$$
F (x, y) = 0, \quad F (x + \Delta x, y + \Delta y) = 0.
$$

使用微分中值定理, $\exists\theta(0<\theta<1)$ , 使得

$$
0 = F (x + \Delta x, y + \Delta y) - F (x, y)
$$

证明.

$$
\Rightarrow \frac {\Delta y}{\Delta x} = - \frac {F _ {x} (x + \theta \Delta x , y + \theta \Delta y)}{F _ {y} (x + \theta \Delta x , y + \theta \Delta y)}
$$

因 $f, F_x, F_y$ 都是连续函数, 故 $\Delta x \to 0$ 时 $\Delta y \to 0$ , 并有

$$
\begin{array}{l} f ^ {\prime} (x) = \lim _ {\Delta x \to 0} \frac {\Delta y}{\Delta x} = - \lim _ {\Delta x \to 0} \frac {F _ {x} (x + \theta \Delta x , y + \theta \Delta y)}{F _ {y} (x + \theta \Delta x , y + \theta \Delta y)} \\ = - \frac {F _ {x} (x , y)}{F _ {y} (x , y)}, \quad (x, y) \in I \times J. \\ \end{array}
$$

显然 $f'(x)$ 也是连续函数.

注 1 当 $F(x,y)$ 存在二阶连续偏导数时, 所得隐函数也二阶可导. 应用两次复合求导法, 得

$$
F _ {x} (x, y) + F _ {y} (x, y) y ^ {\prime} = 0,
$$

$$
F _ {x x} + F _ {x y} y ^ {\prime} + \left(F _ {y x} + F _ {y y} y ^ {\prime}\right) y ^ {\prime} + F _ {y} y ^ {\prime \prime} = 0.
$$

将 (2) 式代入上式, 经整理后得到

$$
\begin{array}{l} y ^ {\prime \prime} = - \frac {1}{F _ {y}} \left(F _ {x x} + 2 F _ {x y} y ^ {\prime} + F _ {y y} y ^ {\prime 2}\right) \\ = \frac {2 F _ {x} F _ {y} F _ {x y} - F _ {y} ^ {2} F _ {x x} - F _ {x} ^ {2} F _ {y y}}{F _ {y} ^ {3}}. \\ \end{array}
$$

# 注 2 利用公式隐函数的一阶、二阶导数公式求隐函数的极值:

(a) 求使 $y' = 0$ 的点 $A(x, y)$ ，即 $\left\{\begin{aligned} F &= 0 \\ F_x &= 0 \end{aligned}\right.$ 的解.

(b) 在点 A 处因 $F_{x}=0$ ，而使 (3)

$$
y ^ {\prime \prime} = \frac {2 F _ {x} F _ {y} F _ {x y} - F _ {y} ^ {2} F _ {x x} - F _ {x} ^ {2} F _ {y y}}{F _ {y} ^ {3}}
$$

化简为

$$
\left. y ^ {\prime \prime} \right| _ {A} = - \left. \frac {F _ {x x}}{F _ {y}} \right| _ {A}. \tag {4}
$$

(c) 由极值判别法, 当 $y''|_A < 0$ (或 $>0$ ) 时, 隐函数 $y = f(x)$ 在 $\tilde{x}$ 取得极大值 (或极小值) $\tilde{y}$ .

# 注 3 由方程

$$
F (x, y, z) = 0 \tag {5}
$$

确定隐函数 $z = f(x, y)$ 的相关定理简述如下:

设在以点 $P_{0}(x_{0},y_{0},z_{0})$ 为内点的某区域 $D\subset R^{3}$ 上，F 的所有一阶偏导数都连续，并满足

$$
F \left(x _ {0}, y _ {0}, z _ {0}\right) = 0, F _ {z} \left(x _ {0}, y _ {0}, z _ {0}\right) \neq 0.
$$

则存在某邻域 $U(P_{0}) \subset D$ ，在其内存在惟一的、连续可微的隐函数 $z = f(x, y)$ ，且有

$$
f _ {x} = \frac {\partial z}{\partial x} = - \frac {F _ {x}}{F _ {z}}, \quad f _ {y} = \frac {\partial z}{\partial y} = - \frac {F _ {y}}{F _ {z}} \tag {6}
$$

更一般地，由方程

$$
F \left(x _ {1}, x _ {2}, \dots , x _ {n}, y\right) = 0
$$

确定隐函数 $y = f(x_{1}, x_{2}, \cdots, x_{n})$ 的相关定理，见定理 18.2，这里不再详述.

# 隐函数求导举例

# 例 (1)

试讨论双纽线方程

$$
\left(x ^ {2} + y ^ {2}\right) ^ {2} - x ^ {2} + y ^ {2} = 0
$$

所能确定的隐函数 $y = f(x)$ 或 $x = g(y)$ 的极值.

解 令 $F(x, y) = (x^2 + y^2)^2 - x^2 + y^2$ ，它有连续的

$$
F _ {x} = 4 x \left(x ^ {2} + y ^ {2}\right) - 2 x, F _ {y} = 4 y \left(x ^ {2} + y ^ {2}\right) + 2 y.
$$

求解 $\left\{\begin{array}{l}F(x,y)=0\\F_{x}(x,y)=0\end{array}\right.$ 与 $\left\{\begin{array}{l}F(x,y)=0\\F_{y}(x,y)=0\end{array}\right.$ ，分别得到

$$
F _ {x} (0, 0) = F _ {x} \left(\pm \frac {\sqrt {6}}{4}, \pm \frac {\sqrt {2}}{4}\right) = 0
$$

$$
F _ {y} (0, 0) = F _ {y} (\pm 1, 0) = 0.
$$

所以，

除 $(0,0)$ , $(\pm1,0)$ 这三点外，曲线上在其他所有点处都存在局部的可微隐函数 $y = f(x)$ .
同理, 除 $(0,0)$ , $\left(\pm\frac{\sqrt{6}}{4},\pm\frac{\sqrt{2}}{4}\right)$ 这五点外，曲线上在其他所有点处都存在局部的可微隐函数

$$
x = g (y).
$$

再考虑隐函数 $y = f(x)$ 的极值. 由于

$$
F _ {x x} (x, y) = 2 \left(6 x ^ {2} + 2 y ^ {2} - 1\right),
$$

$$
F _ {y} \left(\pm \frac {\sqrt {6}}{4}, \frac {\sqrt {2}}{4}\right) = \frac {\sqrt {2}}{2}, F _ {x x} \left(\pm \frac {\sqrt {6}}{4}, \frac {\sqrt {2}}{4}\right) = \frac {3}{2},
$$

$$
y ^ {\prime \prime} | _ {\left(\pm \frac {\sqrt {6}}{4}, \frac {\sqrt {2}}{4}\right)} ^ {4} = - \frac {3}{2} / \frac {\sqrt {2}}{2} = - \frac {3 \sqrt {2}}{2} <   0
$$

因此， $f(x)$ 在 $x = \pm \frac{\sqrt{6}}{4}$ 处取得极大值 $\frac{\sqrt{2}}{4}$

由对称性又知, $f(x)$ 在 $x = \pm \frac{\sqrt{6}}{4}$ 处还取得极小值 $\left(-\frac{\sqrt{2}}{4}\right)$ .

# 例 (2)

讨论笛卡儿叶形线 (图 18-4)

$$
x ^ {3} + y ^ {3} = 3 a x y \quad (a > 0)
$$

所确定的隐函数 $y = f(x)$ 的存在性, 并求其一阶、二阶导数.

![](images/bebcaf973604d845f8442ebd504e78be32b0e1542a6d6f1a24bee3234539b115.jpg)

<details>
<summary>text_image</summary>

y
3√4a
3√2a
x² = ay
O
A
B
3√2a 3√4a x
x + y = -a
</details>

图18-4

解 令 $F(x, y) = x^3 + y^3 - 3axy$ . 先求出在曲线 (7) 上使 $F_y = 3(y^2 - ax) = 0$ 的点为 $O(0, 0), B(\sqrt[3]{4}a, \sqrt[3]{2}a)$ . 除此两点外, 方程 (7) 在其他各点处都能确定局部的隐函数 $y = f(x)$ .

由隐函数求导公式 (2) 求得

$$
y ^ {\prime} = - \frac {F _ {x}}{F _ {y}} = - \frac {3 (x ^ {2} - a y)}{3 (y ^ {2} - a x)} = \frac {a y - x ^ {2}}{y ^ {2} - a x}.
$$

为了求出二阶导数, 要使用公式 (3), 先算出:

$$
2 F _ {x} F _ {y} F _ {x y} = - 5 4 a \left(y ^ {2} - a x\right) \left(x ^ {2} - a y\right),
$$

$$
F _ {y} ^ {2} F _ {x x} = 5 4 x \left(y ^ {2} - a x\right) ^ {2},
$$

$$
F _ {x} ^ {2} F _ {y y} = 5 4 y \left(x ^ {2} - a y\right) ^ {2}.
$$

所以 $y'' = \frac{2F_x F_y F_{xy} - F_y^2 F_{xx} - F_x^2 F_{yy}}{F_y^3}$

$$
= \frac {- 5 4 \left[ a (y ^ {2} - a x) (x ^ {2} - a y) + x (y ^ {2} - a x) ^ {2} + y (x ^ {2} - a y) ^ {2} \right]}{2 7 (y ^ {2} - a x) ^ {3}}
$$

$$
= \frac {- 2 \left[ - 3 a x ^ {2} y ^ {2} + x y \left(x ^ {3} + y ^ {3} + a ^ {3}\right) \right]}{\left(y ^ {2} - a x\right) ^ {3}}
$$

$$
= \frac {- 2 \left[ - 3 a x ^ {2} y ^ {2} + x y \left(3 a x y + a ^ {3}\right) \right]}{\left(y ^ {2} - a x\right) ^ {3}}
$$

$$
= - \frac {2 a ^ {3} x y}{(y ^ {2} - a x) ^ {3}}.
$$

类似于例 1 的方法, 求出曲线上使 $y' = 0$ 的点为 $A(\sqrt[3]{2}a, \sqrt[3]{4}a)$ . 在几何上, 它是两条曲线

$$
F (x, y) = 0 \text {和} F _ {x} (x, y) = 0
$$

的交点 (见图).

容易验证 $y''|_{A} = -\frac{4}{\sqrt[3]{2}a} < 0$ ，所以隐函数 $y = f(x)$ 在点 A 取得极大值 $\sqrt[3]{4}a$ .

以上讨论同时说明, 该曲线在点 A 和 B 分别有水平切线和垂直切线.

# 例 (3)

试求由方程 $xyz^{3} + x^{2} + y^{3} - z = 0$ 所确定的隐函数 $z = f(x, y)$ 在点 $P(0, 1, 1)$ 处的全微分.

# 解法 1 (形式计算法)

对方程两边微分, 整理得

$$
\begin{array}{l} \left(y z ^ {3} + 2 x\right) \mathrm{d} x + \left(x z ^ {3} + 3 y ^ {2}\right) \mathrm{d} y \\ + \left(3 x y z ^ {2} - 1\right) \mathrm{d} z = 0, \\ \end{array}
$$

将 $(x,y,z) = (0,1,1)$ 代入，又得

$$
\begin{array}{l} \mathbf {d} x + 3 \mathbf {d} y - \mathbf {d} z = 0, \\ \Rightarrow d z | _ {P} = \mathbf {d} x + 3 \mathbf {d} y. \\ \end{array}
$$

# 解法 2 (隐函数法)

设

$$
F (x, y, z) = x y z ^ {3} + x ^ {2} + y ^ {3} - z.
$$

由于 $F(0,1,1)=0, F_{x}, F_{y}, F_{z}$ 在 $R^{3}$ 上处处连续，而

$$
F _ {z} (0, 1, 1) = \left(3 x y z ^ {2} - 1\right) \bigg | _ {P} = - 1 \neq 0,
$$

因此在点 P 附近能惟一地确定连续可微的隐函数 $z = z(x, y)$ ; 且可求得它的偏导数如下:

$$
\frac {\partial z}{\partial x} = - \frac {F _ {x}}{F _ {z}} = \frac {y z ^ {3} + 2 x}{1 - 3 x y z ^ {2}}, \quad \frac {\partial z}{\partial y} = - \frac {F _ {y}}{F _ {z}} = \frac {x z ^ {3} + 3 y ^ {2}}{1 - 3 x y z ^ {2}}.
$$

以 $(x,y,z)=(0,1,1)$ 代入，便得到

$$
\left. z _ {x} \right| _ {P} = 1, \left. z _ {y} \right| _ {P} = 3, \left. \mathrm{d} z \right| _ {P} = \mathrm{d} x + 3 \mathrm{d} y.
$$

# 例 (4)

# 用隐函数方法处理反函数的存在性及其导数

解 设 $y = f(x)$ 在 $x_{0}$ 的某邻域内有连续的导函数 $f'(x)$ ，且 $f(x_{0}) = y_{0}$ 。现在来考察方程

$$
F (x, y) = y - f (x) = 0. \tag {8}
$$

由于 $F(x_{0},y_{0})=0,F_{y}=1,F_{x}(x_{0},y_{0})=-f'(x_{0})$ ，因此只要 $f'(x_{0})\neq0$ ，就能满足隐函数定理的所有条件，由方程（8）便能确定连续可微的隐函数

$$
x = g (y), \quad y \in U \left(y _ {0}\right).
$$

因它满足 $F(y, g(y)) = y - f(g(y)) \equiv 0$ ，故它就是 $y = f(x)$ 的反函数。应用隐函数求导公式，可得

$$
g ^ {\prime} (y) = \frac {\mathrm{d} x}{\mathrm{d} y} = - \frac {F _ {y}}{F _ {x}} = - \frac {1}{- f ^ {\prime} (x)} = \frac {1}{f ^ {\prime} (x)}.
$$

# 例 (5)

设 $z = z(x,y)$ 是由 $F(x - z,y - z) = 0$ 所确定的隐函数，其中 $\pmb{F}$ 具有连续的二阶偏导数，试证： $z_{xx} + 2z_{xy} + z_{yy} = 0.$

# 证明.

易知 $F_{x} = F_{1}, F_{y} = F_{2}, F_{z} = -(F_{1} + F_{2})$ ，于是有

$$
z _ {x} = F _ {1} / \left(F _ {1} + F _ {2}\right), \quad z _ {y} = F _ {2} / \left(F _ {1} + F _ {2}\right).
$$

由此得到 $z_{x} + z_{y} = 1$ ，再分别对 x 与 y 求偏导数，又得 $z_{xx} + z_{yx} = 0, z_{xy} + z_{yy} = 0$ 。因在假设条件下， $z_{xy} = z_{yx}$ ，故将此两式相加便得所需结果。

# 复习思考题

1. 在隐函数的定义中, 为什么强调必须指出因变量的取值范围? (结合例题加以说明.)  
2. 在定理 18.1 对隐函数连续性进行证明时, 最后为什么要用到隐函数的惟一性?  
3. 设 $F(x, y, z) = 0$ 能确定连续可微的隐函数:

$$
x = x (y, z), y = y (z, x), z = z (x, y).
$$

验证： $\frac{\partial x}{\partial y}\cdot \frac{\partial y}{\partial z}\cdot \frac{\partial z}{\partial x} = -1\cdot (\text{由此能说明些什么？})$

4. 试对例 3 的两种解法（形式计算法与隐函数法）作一比较，指出两者各有哪些优缺点？

# 作业

p. 156

1、3 单