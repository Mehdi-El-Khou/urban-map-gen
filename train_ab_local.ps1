# Train / test Pix2Pix A and B locally (Python 3.12 + CUDA).
# Repo flags: no --gpu_ids / --display_id (newer CycleGAN fork uses init_ddp).
$ErrorActionPreference = "Stop"
$py = "C:\Users\mehdi\AppData\Local\Programs\Python\Python312\python.exe"
$repo = Join-Path $PSScriptRoot "pytorch-CycleGAN-and-pix2pix"
Set-Location $repo
$env:PYTHONUNBUFFERED = "1"

$common = @(
  "--dataroot", "./datasets/maps_prepared_256",
  "--direction", "AtoB",
  "--batch_size", "4",
  "--load_size", "286",
  "--crop_size", "256",
  "--preprocess", "resize_and_crop",
  "--n_epochs", "10",
  "--n_epochs_decay", "0",
  "--save_epoch_freq", "5",
  "--save_latest_freq", "2000",
  "--num_threads", "0",
  "--no_html",
  "--print_freq", "100",
  "--display_freq", "99999"
)

Write-Host "=== TRAIN A (pix2pix) ==="
& $py train.py --name maps_A_pix2pix --model pix2pix @common
if ($LASTEXITCODE -ne 0) { throw "TRAIN_A failed: $LASTEXITCODE" }

Write-Host "=== TRAIN B (pix2pix_edge) ==="
& $py train.py --name maps_B_pix2pix_edge --model pix2pix_edge --lambda_edge 10.0 @common
if ($LASTEXITCODE -ne 0) { throw "TRAIN_B failed: $LASTEXITCODE" }

Write-Host "=== TEST A ==="
& $py test.py --dataroot ./datasets/maps_prepared_256 --name maps_A_pix2pix --model pix2pix --direction AtoB --phase test --num_test 20 --eval --results_dir ./results
if ($LASTEXITCODE -ne 0) { throw "TEST_A failed: $LASTEXITCODE" }

Write-Host "=== TEST B ==="
& $py test.py --dataroot ./datasets/maps_prepared_256 --name maps_B_pix2pix_edge --model pix2pix_edge --direction AtoB --phase test --num_test 20 --eval --results_dir ./results
if ($LASTEXITCODE -ne 0) { throw "TEST_B failed: $LASTEXITCODE" }

Write-Host "OK A+B trained and tested."
