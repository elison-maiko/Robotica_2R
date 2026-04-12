## 1.1 Blocos homogêneos e transformações

<<<<<<< HEAD
Matrizes de rotação em torno de z e translação em x:

$$
R_z(\theta) = 
\begin{bmatrix} 
\cos\theta & -\sin\theta & 0 & 0 \\ 
\sin\theta & \cos\theta & 0 & 0 \\ 
0 & 0 & 1 & 0 \\ 
0 & 0 & 0 & 1 
\end{bmatrix}
$$

$$
T_x(L) = 
\begin{bmatrix} 
1 & 0 & 0 & L \\ 
0 & 1 & 0 & 0 \\ 
0 & 0 & 1 & 0 \\ 
0 & 0 & 0 & 1 
\end{bmatrix}
=======
Matriz de rotação em torno de z e translação em x:

$$
R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 & 0 \\ \sin\theta & \cos\theta & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}, \quad T_x(L) = \begin{bmatrix} 1 & 0 & 0 & L \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}
>>>>>>> edf30e05f74e9642ff4d7cf5887e61ac7df0a39b
$$

A matriz de transformação de cada elo é dada por $A_i = R_z(\theta_i) T_x(L_i)$. Para o robô 2R, a posição do efetuador é extraída da matriz:

$$
A_{02} = A_1 A_2
$$

## 1.2 Cinemática Direta e Inversa

As equações de posição são:

$$
x = L_1 \cos(\theta_1) + L_2 \cos(\theta_1 + \theta_2)
$$
$$
y = L_1 \sin(\theta_1) + L_2 \sin(\theta_1 + \theta_2)
$$

E a solução para a cinemática inversa ($\theta_2$):

$$
\cos\theta_2 = \frac{x^2 + y^2 - L_1^2 - L_2^2}{2 L_1 L_2}
$$

## 1.3 Espaço de trabalho (2R)

Anel centrado na origem:

$$
r_{\min} = |L_1 - L_2|, \quad
r_{\max} = L_1 + L_2.
$$

Para evitar singularidades (elos colineares), adote margem $\alpha$ (rad) e use:

$$
r_{\text{low}} = \sqrt{L_1^2 + L_2^2 - 2L_1L_2\cos\alpha}, \qquad
r_{\text{high}} = \sqrt{L_1^2 + L_2^2 + 2L_1L_2\cos\alpha}.
<<<<<<< HEAD
$$
=======
$$
>>>>>>> edf30e05f74e9642ff4d7cf5887e61ac7df0a39b
