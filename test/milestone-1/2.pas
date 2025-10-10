program TestLexer;
{ This is a comment }
var
  x, y, z: integer;
  result: real;
  flag: boolean;
  ch: char;
  arr: array[1..10] of integer;

begin
  x := 10;
  y := 20;
  z := x + y * 2 - 5 div 2 mod 3;
  
  (* Multi-line
     comment test *)
  
  if x > y then
    result := 3.14159
  else if x < y then
    result := 2.71828
  else if x <> y then
    result := 1.41421
  else if x >= y then
    result := 0.0
  else if x <= y then
    result := -1.0;
  
  flag := (x = y) and (y = z) or not (x <> z);
  
  ch := 'A';
  
  for x := 1 to 10 do
    writeln('Count: ', x);
  
  while x > 0 do
  begin
    x := x - 1;
  end;
end.