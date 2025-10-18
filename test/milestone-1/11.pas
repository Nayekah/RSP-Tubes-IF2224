PrOgRaM Cases;

VaR
  A, b: INTEGER;

BeGiN
  A := 10 DiV
       3;
  b := (A MoD 2)
       Or 0;
  IF b <> 0 ThEn
  BeGiN
    b := b + 1
  EnD
  eLsE
  BeGiN
    b := 0
  EnD;
EnD.