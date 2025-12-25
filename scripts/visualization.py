import os
import matplotlib.pyplot as plt
import seaborn as sns

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def plot_campaign_purchases(df, output_dir):
    ensure_dir(output_dir)

    plt.figure(figsize=(10,6))
    sns.barplot(x='compaign', y='total_purchases', data=df, color='steelblue')
    sns.despine(left=True)
    plt.title('Total Purchases by Campaign', weight='bold')
    plt.xlabel('Campaign')
    plt.ylabel('Total Purchases')

    for i, v in enumerate(df['total_purchases']):
        plt.text(i, v, int(v), ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig(f"{output_dir}/total_purchases_by_campaign.png", dpi=300)
    plt.close()

def plot_campaign_acceptance(dist, output_dir):
    ensure_dir(output_dir)

    plt.figure(figsize=(8,6))
    bars = plt.bar(dist.index, dist.values, color='steelblue')
    sns.despine(left=True)
    plt.title('Campaigns Accepted per Customer', weight='bold')
    plt.xlabel('Campaigns Accepted')
    plt.ylabel('Customers')

    for bar in bars:
        plt.text(bar.get_x() + bar.get_width()/2,
                 bar.get_height(),
                 int(bar.get_height()),
                 ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig(f"{output_dir}/campaign_acceptance_distribution.png", dpi=300)
    plt.close()

def plot_web_behavior(df, output_dir):
    ensure_dir(output_dir)

    plt.figure(figsize=(6, 4))
    plt.scatter(df['numwebvisitsmonth'], df['numwebpurchases'])
    plt.xlabel('Website Visits per Month')
    plt.ylabel('Website Purchases')
    plt.title('Website Visits vs Purchases')
    plt.tight_layout()
    plt.savefig(f"{output_dir}/web_visits_vs_purchases.png", dpi=300)
    plt.close()

    plt.figure(figsize=(6, 4))
    plt.hist(df['web_conversion_rate'], bins=30)
    plt.title('Web Conversion Rate Distribution')
    plt.xlabel('Conversion Rate')
    plt.ylabel('Customers')
    plt.tight_layout()
    plt.savefig(f"{output_dir}/web_conversion_rate_distribution.png", dpi=300)
    plt.close()

def plot_age_education(age_purchases, edu_purchases, output_dir):
    ensure_dir(output_dir)

    age_purchases.plot(kind='bar', figsize=(8, 5), color='steelblue')
    plt.title('Average Purchases by Age Group', weight='bold')
    plt.xlabel('Age Group')
    plt.ylabel('Average Purchases')
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/avg_purchases_by_age.png", dpi=300)
    plt.close()

    edu_purchases.plot(kind='bar', figsize=(8,5), color='steelblue')
    plt.title('Average Purchases by Education', weight='bold')
    plt.xlabel('Education')
    plt.ylabel('Average Purchases')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{output_dir}/avg_purchases_by_education.png", dpi=300)
    plt.close()
