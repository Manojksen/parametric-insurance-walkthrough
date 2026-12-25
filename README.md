# Parametric Insurance Walkthrough

**Manoj Kumar Sen** · [LinkedIn](https://www.linkedin.com/in/manoj-kumar-sen-3b5243168)

How I design and price parametric (index-based) weather covers: the index families, one product built from data to premium, the checks behind it, and a portfolio view of the risk.

**[Open the full deck (PDF, 22 slides)](parametric-walkthrough.pdf)**

| Slides | Topic |
|---|---|
| 1–3 | About me, and the covers I have built in eight countries |
| 4–8 | Index families: excess rain, drought, cyclone, temperature and disease |
| 9–15 | Worked example: a dairy heat index for North Gujarat, from grid mapping to premium and basis risk |
| 16–19 | How I choose data, build a product and check it |
| 20–22 | Portfolio risk and capital |

Client names and live figures are left out. Charts and payout tables marked illustrative use example numbers.

## Slides

![Cover](slides/01.png)

![About me](slides/02.png)

![Covers by country](slides/03.png)

![Excess rainfall index](slides/04.png)

![Excess rainfall: from rain to payout](slides/05.png)

![Deficit rainfall and drought index](slides/06.png)

![Cyclone index](slides/07.png)

![Temperature and disease covers](slides/08.png)

![Worked example: a dairy heat index](slides/09.png)

![Product definition](slides/10.png)

![Grid mapping: villages to ERA5 nodes](slides/11.png)

![The index in one season](slides/12.png)

![Pricing: 33 seasons of payouts](slides/13.png)

![From burn cost to premium](slides/14.png)

![Basis risk: temperature alone misses humid heat](slides/15.png)

![Basis risk should be measured, not assumed](slides/16.png)

![Seven steps to build a product](slides/17.png)

![The checks behind each step](slides/18.png)

![The method, as working code](slides/19.png)

![Do payouts happen together?](slides/20.png)

![From single triggers to a priced portfolio](slides/21.png)

![Where I can help](slides/22.png)

## Run the portfolio simulation

The numbers on slide 21 come from a short script on the illustrative payouts in `code/example_payouts.csv`.

```bash
pip install numpy
python code/portfolio_risk.py
```
