# Groq model comparison (free tier)

Paragraph token counts: cl100k_base=112, o200k_base=101

Latency = median of 3 run(s). Actual spend on the free tier is $0; cost columns use paid-tier list prices so models can be compared.

| Model | Type | Task | In tok | Out tok | TTFT (s) | Total (s) | Tok/s | List cost / call | List cost / 1k calls | Quality note |
|---|---|---|---|---|---|---|---|---|---|---|
| openai/gpt-oss-120b | large reasoning (thinks first) | cheap (classify) | 110 | 104 | 0.25 | 0.47 | 498 | $0.000079 | $0.0789 | TODO |
| openai/gpt-oss-120b | large reasoning (thinks first) | hard (reasoning) | 165 | 1219 | 0.42 | 2.9 | 482 | $0.000756 | $0.7561 | TODO |

## Outputs (read these to fill the quality column)

### openai/gpt-oss-120b - cheap (classify)

NEUTRAL

### openai/gpt-oss-120b - hard (reasoning)

**(1) Bat‑and‑ball**

Let the ball cost \(x\) dollars.  
Then the bat costs \(x+1.00\) dollars.

\[
x+(x+1.00)=1.10\;\Longrightarrow\;2x+1.00=1.10\;\Longrightarrow\;2x=0.10\;\Longrightarrow\;x=0.05.
\]

\[
\boxed{\text{Ball = \$0.05}}
\]

---

**(2) Machines and widgets**

Three machines produce 3 widgets in 3 min, so the **total** production rate is  

\[
\frac{3\text{ widgets}}{3\text{ min}} = 1\text{ widget/min}.
\]

Since the three machines share this rate equally, each machine makes  

\[
\frac{1}{3}\text{ widget/min}.
\]

With 100 machines the combined rate is  

\[
100 \times \frac{1}{3}= \frac{100}{3}\text{ widgets/min}.
\]

Time to make 100 widgets:

\[
\text{time}= \frac{100\text{ widgets}}{100/3\text{ widgets/min}} = 3\text{ min}.
\]

(Equivalently, each machine makes one widget in 3 min, so 100 machines make 100 widgets in the same 3 min.)

\[
\boxed{3\text{ minutes}}
\]

---

**(3) Expected flips to get two heads in a row**

Define  

- \(E\): expected flips starting with no previous head.  
- \(E_H\): expected flips when the previous flip was a head (i.e., we have a streak of one H).

From the start:

\[
E = 1 + \tfrac12E_H + \tfrac12E \quad\text{(flip once; H → state }E_H\text{, T → stay)}.
\]

From state \(E_H\):

\[
E_H = 1 + \tfrac12\cdot0 + \tfrac12E = 1 + \tfrac12E \quad\text{(H finishes, T resets)}.
\]

Solve the system:

1. \(E = 1 + \tfrac12E_H + \tfrac12E \;\Rightarrow\; \tfrac12E = 1 + \tfrac12E_H \;\Rightarrow\; E = 2 + E_H.\)

2. Substitute \(E_H = 1 + \tfrac12E\) into the above:

\[
E = 2 + 1 + \tfrac12E = 3 + \tfrac12E \;\Rightarrow\; \tfrac12E = 3 \;\Rightarrow\; E = 6.
\]

\[
\boxed{6\text{ flips (on average)}}
\]
