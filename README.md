# Thuy Duyen | E-commerce Portfolio

Bilingual career portfolio, three academic case studies, a résumé, and two reproducible practice projects. Run `python3 -m http.server 8000` and open http://localhost:8000; the dashboard fetches `projects/sales-analytics/orders.json` over HTTP. [Open the live portfolio](https://duyennguyen31241024085-ctrl.github.io/ecommerce-portfolio/).


## Repository structure

| Folder | Contents |
| --- | --- |
| [assets/](assets/) | Website CSS, JavaScript and locally hosted fonts |
| [resume/](resume/) | [E-commerce résumé (PDF)](resume/CV_Thuy_Duyen_Ecommerce.pdf) |
| [projects/say-hi/](projects/say-hi/) | Social commerce case study and campaign images |
| [projects/yody/](projects/yody/) | Omnichannel retail strategy and ten original presentation slides |
| [projects/washup/](projects/washup/) | Marketplace case study and demo screenshots |
| [projects/sales-analytics/](projects/sales-analytics/) | Synthetic order dataset, SQL and reproducible Python scripts |
| [projects/marketplace-growth/](projects/marketplace-growth/) | Editable scenario model (simulated assumptions) |

`index.html` is the GitHub Pages entry point. Each project folder has a short overview.

## Academic projects

- Trái Cây Sấy Hi: E-commerce Management, group 4; Project Manager and Content & Creative Lead.
- YODY: E-commerce Business Strategy, team strategy proposal.
- WASHUP: E-commerce Application Development, group 6; Voucher & Promotion and Review, a laundry services marketplace.

## Project documentation
AI-assisted practice assets prepared for Nguyen Phan Thuy Duyen. Review the code, reproduce outputs, and be able to explain calculations before claiming independent proficiency. The practice labs use synthetic data only. Trái Cây Sấy Hi and YODY case studies use aggregate figures from academic team reports; no raw customer records or complete private group reports are published; the YODY gallery contains ten selected slides approved for publication. WASHUP screenshots are demo evidence.

## Project 1: Sales performance
720 reproducible synthetic order records for January–June 2026; three channels, three categories. Run `python3 projects/sales-analytics/generate.py` then `python3 projects/sales-analytics/load_sqlite.py` (Python standard library only). SQL is SQLite. Net sales excludes returns/cancellations and includes discounts; AOV divides recognized sales by completed orders. Return rate uses completed + returned orders, excluding cancelled. Contribution subtracts modeled COGS, platform fees and fulfillment/reverse cost, excluding fixed expenses, marketing and tax. The browser dashboard applies the same definitions.

## Project 2: Marketplace launch scenario
Run `python3 projects/marketplace-growth/marketplace-model.py`. Inputs are illustrative assumptions, not official platform fees or real campaign performance. Test conservative, base and growth scenarios. Contribution is after modeled advertising but before fixed overhead and taxes. ROAS uses recognized net sales over ad spend, not ad-attributed revenue; it is a planning proxy. Test price, conversion, return rate and discount; verify assumptions with actual seller data before spending.

## Suggested next steps
Validate a real competitor sample by recording date, product, listing price, vouchers, reviews and channel; replace illustrative values with verified data. Import `projects/sales-analytics/orders.json` into Power BI or use the SQL output. Add your own observations and decision memo, not invented results.

English is the default entry point, with Vietnamese at [vi.html](vi.html). SAY HI's [operations evidence](projects/say-hi/operations/) contains anonymized aggregate figures only.

To add a profile portrait, replace [assets/profile/profile.jpg](assets/profile/profile.jpg) with a portrait JPG. Both language pages will display it automatically; see [photo instructions](assets/profile/README.md).
