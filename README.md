<div align="center">

<img src="assets/banner.svg" width="100%" alt="Ahmed Berrada, Software and AI engineer" />

<img src="assets/typing.svg" width="780" alt="Apprentice at Siemens Mobility, order book engine in Java 21 and C++17, available September 2027" />

<br/>

Software & AI engineer · C++ · Java · Python · low-latency and safety-critical software · Siemens Mobility apprentice · ESIEA 2027 · open to a full-time role in Paris from September 2027

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ahmed-berrada-293015257/)
[![Portfolio](https://img.shields.io/badge/Portfolio-ahmedberrada.com-1f6f8b?style=for-the-badge&logo=googlechrome&logoColor=white)](https://www.ahmedberrada.com/)
[![Email](https://img.shields.io/badge/Email-Contact-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:ahmed.berrada@proton.me)
![Availability](https://img.shields.io/badge/Available-September_2027-2ea44f?style=for-the-badge)

</div>

<br/>

## Featured projects

<table>
<tr>
<td width="50%" valign="top">

### ☕ [Order_Book](https://github.com/Ahmed-Berrada/Order_Book)
Limit order book matching engine in Java 21: price-time priority, write-ahead journal with crash recovery and replay, FIX 4.4 and REST access, JMH and HdrHistogram benchmarks. Engine alone: 191 ns median, 1.8 µs p99 and about 2.2 M commands per second on a shared 4 vCPU cloud container (method and caveats in [docs/performance.md](https://github.com/Ahmed-Berrada/Order_Book/blob/main/docs/performance.md)).

![Java](https://img.shields.io/badge/Java_21-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

[Repository](https://github.com/Ahmed-Berrada/Order_Book) · [Case study](https://www.ahmedberrada.com/work/order-book)

</td>
<td width="50%" valign="top">

### 📈 [VolArena](https://github.com/Ahmed-Berrada/volarena)
Live, pre-registered benchmark of realized-volatility forecasts on Bitcoin, Ether and Solana: econometric models (HAR, GARCH) against five time-series foundation models. Every forecast is hash-chained and timestamped by two RFC 3161 authorities before its window opens, then scored with QLIKE. Backtest so far: one hour ahead, all five foundation models beat a seasonal log-HAR on BTC and SOL; one week ahead, none beats a plain log-HAR. Live since 29 November 2026.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

[Repository](https://github.com/Ahmed-Berrada/volarena) · [Live leaderboard](https://ahmed-berrada.github.io/volarena/) · [Case study](https://www.ahmedberrada.com/work/volarena)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ⚡ [lob-engine](https://github.com/Ahmed-Berrada/lob-engine)
The C++17 prototype of the same idea (archived): price-time priority, O(1) cancel. Reproduced on an i7-10510U (median of 8 runs): 149 ns median, 460 ns at P99, 5.3 M operations per second. Unit tests run under ASan and UBSan in CI on every push.

![C++](https://img.shields.io/badge/C++17-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![CMake](https://img.shields.io/badge/CMake-064F8C?style=flat-square&logo=cmake&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

[Repository](https://github.com/Ahmed-Berrada/lob-engine)

</td>
<td width="50%" valign="top">

### 🎲 [Monte-Carlo-Option-Pricing](https://github.com/Ahmed-Berrada/Monte-Carlo-Option-Pricing)
Monte Carlo option pricing under geometric Brownian motion: Python loop, NumPy, CuPy and Numba. The honest comparison is the GPU against vectorised NumPy, 16×; the 647× figure is against a pure Python loop.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA-76B900?style=flat-square&logo=nvidia&logoColor=white)

[Repository](https://github.com/Ahmed-Berrada/Monte-Carlo-Option-Pricing)

</td>
</tr>
</table>

Other projects: [Risk-Monitoring-Dashboard](https://github.com/Ahmed-Berrada/Risk-Monitoring-Dashboard) (VaR, GARCH and regime detection for a 3-asset portfolio) · [Market_data_pipeline](https://github.com/Ahmed-Berrada/Market_data_pipeline) (TimescaleDB, Airflow, FastAPI) · [hikaya](https://github.com/Ahmed-Berrada/hikaya) (local-first dictation and meeting notes in Rust, a fork of [Handy](https://github.com/cjpais/Handy)).

<br/>

## By the numbers

<div align="center">

| ⚡ 5.3 M | ⏱️ 149 ns | 🚀 16× | 👥 9 |
|:---:|:---:|:---:|:---:|
| C++ order book ops per second (reproduced) | C++ median matching latency | GPU Monte Carlo vs vectorised NumPy | validators using my Siemens test tool |

</div>

<br/>

## At Siemens Mobility

**Software Engineer (apprenticeship)**, Sept 2025 to Aug 2027. 5G radio CBTC modernization of the Crosstown line of the New York City subway; safety-critical software (CENELEC EN 50128).

- Python **CRG Message Generator**: a simulator of onboard and wayside equipment generating byte-exact radio messages (200+ message types, 300+ scenarios), checked by a pytest suite.
- Robot Framework library used by 9 validators; built with the team the GitLab CI/CD and QEMU/KVM execution environment from scratch.

<br/>

## Tech stack

**Languages**<br/>
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![C](https://img.shields.io/badge/C-00599C?style=for-the-badge&logo=c&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)

**Data and backend**<br/>
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white)

**Tools and cloud**<br/>
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

<img src="assets/footer.svg" width="100%" alt="" />
