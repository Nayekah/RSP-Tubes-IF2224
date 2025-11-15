program Math;

variabel
  x, y, z: integer;
  result: real;
  flag: boolean;
  ch: char;
  arr: larik[1..10] dari integer;

mulai
  x := 10;
  y := 20;
  z := x + y * 2 - 5 bagi 2 mod 3;
  
  jika x > y maka
    result := 3.14159
  selain-itu jika x < y maka
    result := 2.71828
  selain-itu jika x <> y maka
    result := 1.41421
  selain-itu jika x >= y maka
    result := 0.0
  selain-itu jika x <= y maka
    result := -1.0;
  
  flag := (x = y) dan (y = z) atau tidak (x <> z);
  
  ch := 'A';
  
  untuk x := 1 ke 10 lakukan
    writeln('Count: ', x);
  
  selama x > 0 lakukan
  mulai
    x := x - 1;
  selesai;
selesai.