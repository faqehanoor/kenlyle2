# Create folder structure
mkdir downloads -ErrorAction SilentlyContinue
mkdir reports -ErrorAction SilentlyContinue

# Vulnerable plugin list (name + download URL)
$plugins = @(
    @{name="reflex-gallery"; url="https://downloads.wordpress.org/plugin/reflex-gallery.3.1.3.zip"},
    @{name="wp-symposium"; url="https://downloads.wordpress.org/plugin/wp-symposium.15.05.zip"},
    @{name="formcraft"; url="https://downloads.wordpress.org/plugin/formcraft-form-builder.3.8.zip"}
)

foreach ($plugin in $plugins) {
    $zipPath = "downloads\$($plugin.name).zip"
    $destPath = "downloads\$($plugin.name)"
    
    Write-Host "Downloading $($plugin.name)..."
    Invoke-WebRequest -Uri $plugin.url -OutFile $zipPath

    Write-Host "Extracting $($plugin.name)..."
    Expand-Archive $zipPath -DestinationPath $destPath -Force
}

Write-Host "`n✅ All plugins downloaded and extracted!"
Write-Host "Now run: python scan_plugins.py"
