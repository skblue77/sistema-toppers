# Films the 1-minute shorts, one after the other: pueblo, then telefono (waits up to 3 hours for telefono_tiempos.json). To stop it: create PARA.txt in this folder.
$ErrorActionPreference = 'Continue'
$r = 'C:\Users\pedro\cine-loqueteiba\cortos'
$b = 'C:\Program Files\Blender Foundation\Blender 4.5\blender.exe'
$fb = 'C:\Users\pedro\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin'
Set-Location $r
Add-Type -Name Energia -Namespace W -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
function Set-Despierta { [void][W.Energia]::SetThreadExecutionState([uint32]2147483649) }
$script:ultimo = [datetime]::MinValue
function Write-Avance($txt) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $txt" | Out-File "$r\avance.txt" -Append -Encoding utf8; $script:ultimo = Get-Date }
function Get-Hechos($c, $total, $paso) { $n = 0; for ($q = 0; $q -lt $total; $q += $paso) { if (Test-Path ("$c\{0:0000}.png" -f $q)) { $n++ } }; $n }
function Invoke-Pasada($nom, $total, $paso) {
    $c = "$r\cuadros-$nom"
    $meta = [math]::Ceiling($total / $paso)
    for ($i = 0; $i -le 5 -and (Get-Hechos $c $total $paso) -lt $meta; $i++) {
        if ($i -gt 0) { Write-Avance "${nom}: reintento $i de 5 (paso $paso)"; Start-Sleep 10 }
        $env:PASO = "$paso"
        $p = Start-Process $b -ArgumentList '-b','--python',"$r\${nom}3d.py",'--',$c,'1080','96','gpu',"0-$($total - 1)" -RedirectStandardOutput "$r\log_${nom}_p${paso}_i$i.txt" -RedirectStandardError "$r\log_${nom}_p${paso}_i$i.err.txt" -WindowStyle Hidden -PassThru
        while (-not $p.HasExited) {
            Set-Despierta
            if (Test-Path "$r\PARA.txt") { $p.Kill(); Write-Avance 'detenido por PARA.txt'; exit 2 }
            if (((Get-Date) - $script:ultimo).TotalMinutes -ge 5) { Write-Avance "${nom}: $(Get-Hechos $c $total 1) de $total cuadros" }
            Start-Sleep 3
        }
    }
    (Get-Hechos $c $total $paso) -ge $meta
}
Set-Despierta
Write-Avance "inicio, PID $PID"
foreach ($nom in 'pueblo','telefono') {
    $lim = (Get-Date).AddHours(3)
    while (-not (Test-Path "$r\${nom}_tiempos.json")) { Set-Despierta; if ((Test-Path "$r\PARA.txt") -or (Get-Date) -gt $lim) { Write-Avance "${nom}: sin tiempos, termino"; exit 3 }; Start-Sleep 10 }
    Start-Sleep 5
    $fin = (Get-Content "$r\${nom}_tiempos.json" -Raw -Encoding utf8 | ConvertFrom-Json).fin
    $total = [int][math]::Ceiling([double]$fin * 24)
    $c = "$r\cuadros-$nom"
    New-Item -ItemType Directory -Force $c | Out-Null
    Write-Avance "${nom}: $total cuadros"
    [void](Invoke-Pasada $nom $total 24)
    $m = @(for ($q = 0; $q -lt $total; $q += 24) { if (Test-Path ("$c\{0:0000}.png" -f $q)) { "file 'cuadros-$nom/{0:0000}.png'" -f $q } })
    [IO.File]::WriteAllLines("$r\muestra_$nom.txt", [string[]]$m)
    & "$fb\ffmpeg.exe" -v error -y -f concat -safe 0 -i "$r\muestra_$nom.txt" -vf "scale=240:-2,tile=10x$([math]::Ceiling($m.Count / 10))" -frames:v 1 -q:v 2 "$r\muestra_$nom.jpg"
    Write-Avance "muestra_$nom.jpg lista ($($m.Count) cuadros)"
    $ok = Invoke-Pasada $nom $total 1
    $info = 'sin mp4'
    if ($ok) {
        & "$fb\ffmpeg.exe" -v error -y -framerate 24 -start_number 0 -i "$c\%04d.png" -frames:v $total -vf 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p' -c:v libx264 -preset slow -crf 12 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -an -movflags +faststart "$r\${nom}_mudo.mp4"
        $info = (& "$fb\ffprobe.exe" -v error -count_frames -select_streams v:0 -show_entries stream=width,height,nb_read_frames:format=duration,size -of compact "$r\${nom}_mudo.mp4") -join ' '
    }
    $f = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  completo=$ok  $(Get-Hechos $c $total 1) de $total cuadros  $info"
    Write-Avance "${nom}: $f"
    $f | Out-File "$r\listo_$nom.txt" -Encoding utf8
}
[void][W.Energia]::SetThreadExecutionState([uint32]2147483648)
