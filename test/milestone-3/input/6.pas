program TesKomplit;
konstanta
    MAX = 10;
tipe
    NilaiArray = larik [1..MAX] dari real;
    DataSiswa = rekaman
        id: integer;
        listNilai: NilaiArray
    selesai;
variabel
    siswa: DataSiswa;
    i: integer;
    total: real;
mulai
    siswa.id := 1;
    total := 0.0;
    untuk i := 1 ke MAX lakukan
    mulai
        siswa.listNilai[i] := i * 1.5;
        total := total + siswa.listNilai[i]
    selesai;
    writeln('Total: ', total)
selesai.