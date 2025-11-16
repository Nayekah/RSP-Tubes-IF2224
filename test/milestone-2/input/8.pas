program Case;

variabel
  nilai: integer;
  hasil: integer;
  grade: char;

mulai
  nilai := 2;

  kasus nilai dari
    1: hasil := 10;
    2: hasil := 20;
    3: hasil := 30;
    4: hasil := 40;
    5: hasil := 50;
  selesai;

  writeln('Hasil: ', hasil);

  nilai := 85;

  kasus nilai dari
    90: grade := 'A';
    85: grade := 'B';
    80: grade := 'C';
    75: grade := 'D';
    70: grade := 'E';
  selesai;

  writeln('Grade: ', grade);
selesai.
