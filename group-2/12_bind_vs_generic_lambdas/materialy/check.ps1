# Wersja check.sh dla PowerShella (Windows + g++/clang++ z MSYS2 w PATH).
#   powershell -ExecutionPolicy Bypass -File check.ps1
#   $env:CXX = "clang++"; ./check.ps1
$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot
$compiler = if ($env:CXX) { $env:CXX } else { "g++" }
# Katalog kompilatora na początek PATH - inaczej Windows może załadować obcą libstdc++-6.dll
# (objaw: program kończy się kodem -1073741511 i nic nie wypisuje).
$compilerDir = Split-Path -Parent (Get-Command $compiler).Source
$env:PATH = "$compilerDir;$env:PATH"
$buildDir = Join-Path ([System.IO.Path]::GetTempPath()) ("bind-check-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $buildDir | Out-Null
try {
    & $compiler --version | Select-Object -First 1
    foreach ($source in Get-ChildItem examples\*.cpp | Sort-Object Name) {
        $name = $source.BaseName
        $std = if ($name -eq "09_cpp23") { "c++23" } else { "c++20" }
        $exe = Join-Path $buildDir "$name.exe"
        & $compiler "-std=$std" -Wall -Wextra -Wpedantic -Werror $source.FullName -o $exe
        if ($LASTEXITCODE -ne 0) { throw "Blad kompilacji: $name" }
        $actual = (& $exe) -join "`n"
        if ($LASTEXITCODE -ne 0) { throw "Program $name zakonczyl sie kodem $LASTEXITCODE" }
        if ($name -eq "09_cpp23") {
            $actual -split "`n" | ForEach-Object { "    | $_" }
        } else {
            $expected = ((Get-Content "expected\$name.txt") -join "`n")
            if ($actual -ne $expected) {
                Write-Host "--- oczekiwano ---`n$expected`n--- otrzymano ---`n$actual"
                throw "Rozne wyjscie: $name"
            }
        }
        Write-Host "OK $name (-std=$std)"
    }
    Write-Host "Wszystko gra!"
} finally {
    Remove-Item -Recurse -Force $buildDir
}
