program EdgeCases;
var
  num1, num2: integer;
  real_num: real;
  str1, str2: string;
  
procedure TestProc;
begin
  writeln('Testing procedure');
end;

function Add(a, b: integer): integer;
begin
  Add := a + b;
end;

const
  MAX = 100;
  PI = 3.14159;
  
type
  Range = 1..100;
  
begin
  num1 := 42;
  num2 := 0;
  real_num := 123.456;
  
  str1 := 'Hello, World!';
  str2 := 'x';
  
  if num1 >= num2 then
    writeln('Greater or equal');
    
  for num1 := 1 to 10 do
    writeln(num1);
    
  for num1 := 10 downto 1 do
    writeln(num1);
end.