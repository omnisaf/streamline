%% ME 4SS3 - Assignment 1, Question 2
%% 1. Setting up the Workspace
clear; close all; clc;
%% 2. Parameters
T  = 1e-3;              % Sample rate (1 ms)
Tf = 20;                % Final simulation time (20 s)
t  = 0:T:Tf;            % Time vector
n  = 6;                 % Number of states
m  = 1;                 % Number of measurements (only x2 is measured)
%% 3. Continuous-time model from Question 1
% States: [x1; x1dot; x2; x2dot; x3; x3dot]
Ac = [ 0  1  0  0  0  0;
      -4 -1  1  0  0  0;
       0  0  0  1  0  0;
       1  0 -2 -1  1  0;
       0  0  0  0  0  1;
       0  0  1  0 -2 -1];
Bc = [0; 1; 0; 0; 0; 0];   % Force F acts on M1 (M1 = 1 kg)
C  = [0 0 1 0 0 0];        % Output is x2
%% 4. Convert to discrete time (Euler, same method as L08)
A = eye(n) + T*Ac;         % x(k+1) = x(k) + T*xdot(k)
B = T*Bc;
%% 5. Input and storage
F = 2*ones(1,length(t));   % Constant 2 N force
x = zeros(n,length(t));    % States start at zero
z = zeros(m,length(t));    % Measurements start at zero
%% 6. Simulate (no noise)
for k = 1:length(t)-1
    x(:,k+1) = A*x(:,k) + B*F(k);   % State equation
    z(:,k+1) = C*x(:,k+1);          % Measurement equation (z = x2)
end
%% 7. Plot true position of M1 (state 1, NOT the measurement z)
figure; plot(t,x(1,:),'LineWidth',2); grid on;
xlabel('Time (sec)'); ylabel('Position of M1, x_1 (m)');
title('True position x_1 for a constant 2 N input');
%% 8. Percent overshoot of x1
x_final = x(1,end);                 % Steady-state value (about 0.6 m)
[x_peak, i_peak] = max(x(1,:));     % Peak value and where it happens
OS = (x_peak - x_final)/x_final*100;
fprintf('Peak = %.4f m at t = %.3f s\n', x_peak, t(i_peak));
fprintf('Final = %.4f m\n', x_final);
fprintf('Percent overshoot = %.2f %%\n', OS);
%% 9. Optional check: does Question 1 match? (Control Toolbox)
% [num,den] = ss2tf(Ac,Bc,C,0);  % Should give (s^2+s+2)/(s^6+3s^5+11s^4+17s^3+26s^2+18s+10)
