"""Blood bank inventory analysis on synthetic data."""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("blood_units.csv", parse_dates=["collection_date", "expiry_date"])

total = len(df)
wastage = df.status.eq("Expired").mean() * 100
by_group = df.blood_group.value_counts()
status = df.status.value_counts()
waste_group = df.status.eq("Expired").groupby(df.blood_group).mean().mul(100).sort_values()
monthly = df.groupby(df.collection_date.dt.to_period("M")).size()

fig, ax = plt.subplots(2, 2, figsize=(14, 9))
fig.suptitle(f"Blood Bank Inventory (synthetic data) | Units: {total:,} | Wastage: {wastage:.1f}%",
             fontsize=17, fontweight="bold")
for a, data, title, kind in [
    (ax[0, 0], by_group, "Units collected by blood group", "bar"),
    (ax[0, 1], status, "Unit status", "bar"),
    (ax[1, 0], waste_group, "Expired units by blood group (%)", "barh"),
    (ax[1, 1], monthly, "Units collected per month", "line"),
]:
    data.plot(kind=kind, ax=a, color="#C0344D")
    a.set_title(title)
    a.set_xlabel("")
    a.set_ylabel("")
    a.spines[["top", "right"]].set_visible(False)
ax[1, 1].set_ylim(0)
plt.tight_layout()
plt.savefig("dashboard.png", dpi=130)

print(f"Units: {total}  Wastage: {wastage:.1f}%")
print(status, waste_group.round(1), sep="\n")
