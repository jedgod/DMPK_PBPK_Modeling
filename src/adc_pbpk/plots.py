from pathlib import Path
import matplotlib.pyplot as plt


def plot_payload_concentrations(df, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(9, 5))
    for col in ["payload_plasma", "payload_liver", "payload_kidney", "payload_tumor"]:
        plt.plot(df["time_hr"], df[col], label=col.replace("payload_", "").title())
    plt.xlabel("Time (hours)")
    plt.ylabel("Released payload concentration (normalized)")
    plt.title("Full-Body ADC Payload Exposure")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=220)
    plt.close()


def plot_adc_concentrations(df, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(9, 5))
    for col in ["adc_plasma", "adc_liver", "adc_tumor", "adc_rest"]:
        plt.plot(df["time_hr"], df[col], label=col.replace("adc_", "").title())
    plt.xlabel("Time (hours)")
    plt.ylabel("Conjugated ADC concentration (normalized)")
    plt.title("Conjugated ADC Distribution")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=220)
    plt.close()


def plot_sensitivity(results, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(9, 5))
    for label, df in results.items():
        plt.plot(df["time_hr"], df["payload_tumor"], label=label)
    plt.xlabel("Time (hours)")
    plt.ylabel("Tumor payload concentration (normalized)")
    plt.title("Sensitivity Analysis: Tumor Linker Release Rate")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=220)
    plt.close()
