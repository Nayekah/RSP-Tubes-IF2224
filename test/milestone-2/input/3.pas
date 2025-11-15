program Multis;
variabel
  num1, num2: integer;
  real_num: real;
  str1, str2: string;
  
prosedur TestProc;
mulai
  writeln('Testing procedure');
selesai;

fungsi Add(a, b: integer): integer;
mulai
  Add := a + b;
selesai;

konstanta
  MAX = 100;
  PI = 3.14159;
  
tipe
  Range = 1..100;
  
mulai
  num1 := 42;
  num2 := 0;
  real_num := 123.456;
  
  str1 := 'Hello, World!';
  str2 := 'x';
  
  jika num1 >= num2 maka
    writeln('Greater or equal');
    
  untuk num1 := 1 ke 10 lakukan
    writeln(num1);
    
  untuk num1 := 10 turun-ke 1 lakukan
    writeln(num1);
selesai.