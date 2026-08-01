# Starter data

`profit_training.csv` and `demand_history.csv` are generated, **synthetic** datasets.
They are included only to let the profit and demand-training scripts run end to end.
They must not be described as real farmer, buyer, or market data in an interview.

Regenerate them with:

```powershell
python data/generate_starter_data.py
```

## Image classifier data

The classifier needs real labelled images in this structure:

```text
data/images/
  Rice Straw/
  Wheat Straw/
  Corn Husk/
  Sugarcane Bagasse/
  Cotton Stalk/
  Mustard Residue/
  Maize Stalk/
```

Put only real, correctly labelled field photos in these folders. Aim for at least 300 images per class, with different lighting, backgrounds, phones, and crop conditions. Do not use generated images to claim real model accuracy.
