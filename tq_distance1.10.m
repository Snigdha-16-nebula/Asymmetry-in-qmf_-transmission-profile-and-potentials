% Clear environment
clear; clc; close all;

% === Folder path ===
folder = fullfile('MATLAB Drive/distance_1.10');

% Filenames and corresponding labels for legend
fileNames = {
    'output_0.06towards.txt',
    'output_0.04towards.txt', 
    'output_0.02towards.txt',
    'output_sym_1.10.txt',
    'output_0.02_away.txt',
    'output_0.04away.txt',
    'output_0.06away.txt'
};

labels = {
    '-0.06', 
    '-0.04', 
    '-0.02', 
    '0', 
    '+0.02', 
    '+0.04', 
    '+0.06'
};

% === 7 distinguishable RGB colors ===
colorList = [
    0.8500, 0.3250, 0.0980;   % reddish-orange
    0.4660, 0.6740, 0.1880;   % green
    0.3010, 0.7450, 0.9330;   % light blue
    0.4940, 0.1840, 0.5560;   % purple
    0.9290, 0.6940, 0.1250;   % gold
    0.0000, 0.4470, 0.7410;   % deep blue
    0.6350, 0.0780, 0.1840    % maroon
];

% === Create figure ===
fig = figure('Units', 'inches', 'Position', [1, 1, 10, 6], 'PaperPositionMode', 'auto');

% Primary axes
mainAx = axes('Position', [0.13, 0.15, 0.75, 0.75]);
hold(mainAx, 'on'); grid(mainAx, 'off');

% Axis labels
xlabel('q', 'FontSize', 25, 'FontWeight', 'bold', 'FontName', 'Arial');
ylabel('Transmission', 'FontSize', 25, 'FontWeight', 'bold', 'FontName', 'Arial');

% Axes font
mainAx.FontSize = 25;
mainAx.FontName = 'Arial';

% Adjust plot area
mainAx.Position(2) = mainAx.Position(2) + 0.03;
mainAx.Position(4) = mainAx.Position(4) - 0.03;

% === Plot data ===
plotHandles = gobjects(length(fileNames), 1);
for i = 1:length(fileNames)
    filePath = fullfile(folder, fileNames{i});
    data = load(filePath);
    q = data(:,1);
    T = data(:,2) / 1000;

    plotHandles(i) = plot(mainAx, q, T, ...
        'LineStyle', '-', ...
        'LineWidth', 1.0, ...
        'Color', colorList(i,:), ...
        'Marker', 'none');
end

% === Axis limits and ticks ===
mainAx.XLim = [0.638 0.782];
mainAx.YLim = [0 0.9999];
mainAx.XTick = 0.645:0.04:0.78;
mainAx.YTick = 0:0.2:0.9;
mainAx.TickDir = 'out';
mainAx.Box = 'off';
mainAx.XMinorTick = 'on';
mainAx.YMinorTick = 'on';
mainAx.XRuler.MinorTickValues = 0.645:0.005:0.782;
mainAx.YRuler.MinorTickValues = 0:0.05:0.95;

% === Top and right border ===
axPos = mainAx.Position;
annotation('line', ...
    [axPos(1), axPos(1)+axPos(3)], ...
    [axPos(2)+axPos(4), axPos(2)+axPos(4)], ...
    'Color', 'k', 'LineWidth', 1);
annotation('line', ...
    [axPos(1)+axPos(3), axPos(1)+axPos(3)], ...
    [axPos(2), axPos(2)+axPos(4)], ...
    'Color', 'k', 'LineWidth', 1);

% === Legend ===
lgd = legend(plotHandles, labels, ...
    'Interpreter', 'latex', ...
    'Units', 'normalized', ...
    'FontSize', 20, ...
    'FontName', 'Arial', ...
    'FontWeight', 'bold');
title(lgd,'$\gamma_d =$', 'Interpreter','latex','FontSize', 25, ...
    'FontName', 'Arial', ...
    'FontWeight', 'bold');
lgd.Position = [0.132 0.6 0.1 0.15];
lgd.ItemTokenSize = [20, 10];
legend boxoff;

% === Eta text inside plot ===
text(0.698, 0.935, '\eta = 1.10', ...
    'FontSize', 23, ...
    'FontName', 'Arial', ...
    'FontWeight', 'bold', ...
    'Interpreter', 'tex', ...
    'BackgroundColor', 'w', ...
    'EdgeColor', 'k', ...
    'Margin', 4);

% === Export high-res PNG ===
print(fig, '1.10distance1.png', '-dpng', '-r600');
