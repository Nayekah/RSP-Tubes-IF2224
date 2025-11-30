program TesArray;
tipe
    Vektor = larik [1..5] dari integer;
variabel
    v: Vektor;
    idx: integer;
mulai
    idx := 3;
    v[idx] := 100;
    v[1] := v[idx] + 50
selesai.