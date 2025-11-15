program roman;
 
variabel x, y : integer;
mulai y := 1;
   ulangi x := y; write(x, ' ');
      selama x >= 1000 lakukan
         mulai write('m'); x := x - 1000 selesai;
      jika x >= 500 maka
         mulai write('d'); x := x - 500 selesai;
      selama x >= 100 lakukan
         mulai write('c'); x := x - 100 selesai;
      jika x >= 50 maka
         mulai write('l'); x := x - 50 selesai;
      selama x >= 10 lakukan
         mulai write('x'); x := x - 10 selesai;
      jika x >= 5 maka
         mulai write('v'); x := x - 5 selesai;
      selama x >= 1 lakukan
         mulai write('i'); x := x - 1 selesai;
      writeln(' '); y := 2 * y
   sampai y > 5000
selesai.