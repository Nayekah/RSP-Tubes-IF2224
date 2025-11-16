program TestArrayMultidimensional;

konstanta
  BARIS = 3;
  KOLOM = 3;

variabel
  matrix: larik[1..BARIS] dari larik[1..KOLOM] dari integer;
  i, j: integer;
  sum: integer;

mulai
  untuk i := 1 ke BARIS lakukan
  mulai
    untuk j := 1 ke KOLOM lakukan
      matrix[i][j] := i * j;
  selesai;

  sum := 0;
  untuk i := 1 ke BARIS lakukan
    sum := sum + matrix[i][i];

  writeln('Sum diagonal: ', sum);
selesai.
