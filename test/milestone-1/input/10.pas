program TestRunner;

begin
  Writeln(format('Pascal Test version: %s', [PascalTest.version]));
  Writeln('Begin TestRunner');
  Writeln('');

  run();

  Writeln();
  Writeln('All assertions passed');
  Writeln('End')
end.