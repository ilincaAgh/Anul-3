param(
    [Parameter(Mandatory = $true)]
    [string]$SourcePath
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $SourcePath -PathType Leaf)) {
    Write-Error "Fișierul C++ nu există: $SourcePath"
    exit 1
}

$source = Get-Item -LiteralPath $SourcePath
if ($source.Extension -notin @('.cpp', '.cc', '.cxx')) {
    Write-Error 'Deschide un fișier .cpp, .cc sau .cxx înainte să pornești taskul.'
    exit 1
}

$outputPath = [System.IO.Path]::ChangeExtension($source.FullName, '.exe')
$gpp = Get-Command 'g++' -ErrorAction SilentlyContinue
if ($gpp) {
    $compiler = $gpp.Source
} elseif (Test-Path 'C:\msys64\ucrt64\bin\g++.exe') {
    $compiler = 'C:\msys64\ucrt64\bin\g++.exe'
} else {
    $cl = Get-Command 'cl.exe' -ErrorAction SilentlyContinue
    if ($cl) {
        $compiler = $cl.Source
    } else {
        Write-Error @'
Nu am găsit un compilator C++. Instalează MSYS2, apoi deschide MSYS2 UCRT64 și rulează:
  pacman -S --needed mingw-w64-ucrt-x86_64-gcc
Adaugă C:\msys64\ucrt64\bin la PATH și redeschide VS Code.
'@
        exit 1
    }
}

Write-Host "Compilez $($source.Name)..."
if ([System.IO.Path]::GetFileName($compiler) -ieq 'cl.exe') {
    & $compiler '/nologo' '/EHsc' '/std:c++20' $source.FullName "/Fe:$outputPath"
} else {
    & $compiler '-std=c++20' '-Wall' '-Wextra' $source.FullName '-o' $outputPath
}
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

Write-Host "Rulez $([System.IO.Path]::GetFileName($outputPath))..."
& $outputPath
exit $LASTEXITCODE
