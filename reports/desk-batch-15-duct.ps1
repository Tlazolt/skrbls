# Lead 007 desk check: flux passed by a straight, rectangular, specular light duct.
# Diffuse input across the whole entrance section; every wall bounce multiplies by rho.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File reports/desk-batch-15-duct.ps1
# Not a daylight-factor simulation: no collector, distributor, room or sky is modelled.
$ErrorActionPreference = 'Stop'
Add-Type -TypeDefinition @'
using System;
public static class Duct {
  // maxElev < 90 narrows the vertical angle to check sensitivity to the input distribution.
  public static double T(double h, double w, double len, double rho, double maxElev, int n) {
    var r = new Random(1); double sum = 0; int got = 0; double lim = Math.Tan(maxElev * Math.PI / 180.0);
    while (got < n) {
      // cosine-weighted direction about the duct axis
      double u = r.NextDouble(), phi = 2 * Math.PI * r.NextDouble(), s = Math.Sqrt(u);
      double dx = Math.Sqrt(1 - u), dy = s * Math.Cos(phi), dz = s * Math.Sin(phi);
      if (dx <= 1e-9 || Math.Abs(dy / dx) > lim) continue;
      double y = r.NextDouble() * h, z = r.NextDouble() * w;
      double ny = Math.Abs(Math.Floor((y + len * dy / dx) / h));
      double nz = Math.Abs(Math.Floor((z + len * dz / dx) / w));
      sum += Math.Pow(rho, ny + nz); got++;
    }
    return sum / n;
  }
}
'@
$len = 2.91; $w = 3.0; $n = 2000000
$h0 = 0.48; $rho0 = 0.90
foreach ($elev in 90, 60, 45, 35) {
    $base = [Duct]::T($h0, $w, $len, $rho0, $elev, $n)
    "input vertical angle up to $elev deg; base case h=$h0 rho=$rho0 transmission {0:P1}" -f $base
    "duct gain at h=$h0 from rho 0.98 over 0.90: {0:N3}" -f ([Duct]::T($h0, $w, $len, 0.98, $elev, $n) / $base)
    "h_m  rho    duct_T  flux_vs_base(=h/h0*T/T0)"
    foreach ($h in 0.48, 0.45, 0.30, 0.24) {
        foreach ($rho in 0.90, 0.95, 0.98, 0.996) {
            $t = [Duct]::T($h, $w, $len, $rho, $elev, $n)
            '{0:N2} {1:N3}  {2:P1}   {3:N2}' -f $h, $rho, $t, (($h / $h0) * ($t / $base))
        }
    }
}
