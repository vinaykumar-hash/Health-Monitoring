import numpy as np
import matplotlib.pyplot as plt
import os

def generate_ecg_image(filename, is_abnormal=False):
    # Setup plot with standard ECG grid styling
    fig, ax = plt.subplots(figsize=(10, 5))
    
    # Generate time axis
    t = np.linspace(0, 5, 2500)
    
    # Base heart rate (normal ~75 bpm, abnormal ~110 bpm)
    hr = 110 if is_abnormal else 75
    beats = int(hr * 5 / 60)
    
    # Generate a synthetic signal
    signal = np.zeros_like(t)
    
    for i in range(beats):
        beat_t = t - (i * (60/hr)) - 0.2
        
        # P wave
        p = np.where((beat_t > -0.15) & (beat_t < -0.05), 0.15 * np.sin(np.pi * (beat_t + 0.15) / 0.1), 0)
        
        # QRS complex
        q = np.where((beat_t > -0.02) & (beat_t < 0), -0.2 * np.sin(np.pi * (beat_t + 0.02) / 0.02), 0)
        r = np.where((beat_t >= 0) & (beat_t < 0.04), 1.2 * np.sin(np.pi * beat_t / 0.04), 0)
        s = np.where((beat_t >= 0.04) & (beat_t < 0.06), -0.3 * np.sin(np.pi * (beat_t - 0.04) / 0.02), 0)
        
        # T wave (abnormal: T wave inversion)
        if is_abnormal:
            t_wave = np.where((beat_t > 0.15) & (beat_t < 0.35), -0.25 * np.sin(np.pi * (beat_t - 0.15) / 0.2), 0)
            # Add some ST elevation for abnormality
            st = np.where((beat_t >= 0.06) & (beat_t <= 0.15), 0.15, 0)
        else:
            t_wave = np.where((beat_t > 0.15) & (beat_t < 0.35), 0.25 * np.sin(np.pi * (beat_t - 0.15) / 0.2), 0)
            st = 0
            
        signal += p + q + r + s + st + t_wave

    # Add baseline wander and noise
    signal += 0.05 * np.sin(2 * np.pi * 0.5 * t)
    signal += np.random.normal(0, 0.02, len(t))
    
    # Plotting
    ax.plot(t, signal, color='black', linewidth=1)
    
    # Grid styling
    ax.set_xticks(np.arange(0, 5, 0.2)) # Major ticks every 0.2s (1 large box = 5mm = 0.2s)
    ax.set_xticks(np.arange(0, 5, 0.04), minor=True) # Minor ticks every 0.04s (1 small box = 1mm)
    ax.set_yticks(np.arange(-1, 2, 0.5))
    ax.set_yticks(np.arange(-1, 2, 0.1), minor=True)
    
    ax.grid(which='major', color='#ffb2b2', linestyle='-', linewidth=1)
    ax.grid(which='minor', color='#ffe6e6', linestyle='-', linewidth=0.5)
    
    # Hide outer frame
    for spine in ax.spines.values():
        spine.set_visible(False)
        
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.tick_params(axis='both', which='both', length=0)
    
    # Add fake header text
    status = "ABNORMAL" if is_abnormal else "NORMAL"
    hr_text = "110" if is_abnormal else "75"
    ax.text(0.02, 0.95, f"Heart Rate: {hr_text} bpm\nQRS: 90 ms\nPR: 160 ms", 
            transform=ax.transAxes, fontsize=10, family='monospace', va='top')
            
    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    generate_ecg_image("sample_ecg_normal.png", is_abnormal=False)
    print("Created sample_ecg_normal.png")
    generate_ecg_image("sample_ecg_abnormal.png", is_abnormal=True)
    print("Created sample_ecg_abnormal.png")
